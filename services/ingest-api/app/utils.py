# services/ingest-api/app/utils.py
for p in pages["pages"]:
for b in p["blocks"]:
if b["type"] == "text":
blocks.append({
"id": b["id"], "page": p["page"], "type": "text", "bbox": b.get("bbox"),
"text": b.get("text",""), "inline_math": []
})
else:
r = va_map.get(b["id"], {})
blocks.append({
"id": b["id"], "page": p["page"], "type": b["type"], "bbox": b.get("bbox"),
"image_uri": b.get("image_uri"), "caption": b.get("caption"),
"alt_text": r.get("alt_text"),
"chart_struct": r.get("chart_struct"),
"latex": r.get("latex"),
"ocr_table": r.get("ocr_table")
})
unified = {"document_id": doc_id, "meta": {}, "blocks": blocks}
return json.dumps(unified, ensure_ascii=False, indent=2)


def write_markdown(json_path: Path) -> str:
data = json.loads(json_path.read_text(encoding="utf-8"))
lines = [f"# Document {data['document_id']}\n"]
for b in data["blocks"]:
if b["type"] == "text":
lines.append(b.get("text",""))
lines.append("")
else:
uri = Path(b.get("image_uri",""))
cap = b.get("caption") or b.get("alt_text") or ""
lines.append(f"![{cap}]({uri})")
if b.get("alt_text"):
lines.append(f"*Alt:* {b['alt_text']}")
lines.append("")
return "\n".join(lines)