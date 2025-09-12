# services/ingest-api/app/main.py
ensure_dirs([RAW_DIR, ASSETS_DIR, UNIFIED_DIR])


class ParseRequest(BaseModel):
document_id: str


@app.post("/ingest/upload")
async def upload(file: UploadFile = File(...)):
ext = Path(file.filename).suffix.lower()
if ext not in {".pdf", ".docx", ".pptx"}:
raise HTTPException(400, "Only PDF/DOCX/PPTX supported for Sprint 1")
doc_id = uuid.uuid4().hex[:8]
dst = RAW_DIR / f"{doc_id}{ext}"
await save_upload(file, dst)
return {"document_id": doc_id, "path": str(dst)}


@app.post("/ingest/parse")
async def parse(req: ParseRequest):
# 1) Parse blocks via Docling adapter
raw_path = next(RAW_DIR.glob(f"{req.document_id}.*"), None)
if not raw_path:
raise HTTPException(404, "document not found")
pages = parse_document(str(raw_path)) # returns {pages:[{page,width,height,blocks:[]}...]}


# 2) Crop figures/tables/equations → images
crop_results = crop_figure_blocks(req.document_id, pages, ASSETS_DIR)


# 3) Send to VisionAgent (only non-text blocks)
va_payload = crop_results["vision_jobs"]
va_results = await analyze_blocks(va_payload)


# 4) Merge into unified JSON/MD
unified = unify_blocks(req.document_id, pages, va_results, ASSETS_DIR)
json_path = UNIFIED_DIR / f"{req.document_id}.json"
json_path.write_text(unified, encoding="utf-8")


md = write_markdown(json_path)
md_path = UNIFIED_DIR / f"{req.document_id}.md"
md_path.write_text(md, encoding="utf-8")


return {"document_id": req.document_id, "json": str(json_path), "markdown": str(md_path)}


@app.get("/ingest/unified/{document_id}")
def get_unified(document_id: str, format: str = "json"):
p = (UNIFIED_DIR / f"{document_id}.json") if format=="json" else (UNIFIED_DIR / f"{document_id}.md")
if not p.exists():
raise HTTPException(404, "unified not found")
media_type = "application/json" if format=="json" else "text/markdown"
return FileResponse(p, media_type=media_type)