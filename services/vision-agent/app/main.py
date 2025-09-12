# services/vision-agent/app/main.py (mock)
class Item(BaseModel):
doc_id: str
page: int
block_id: str
kind: str
image_uri: str
context: str | None = None


class Batch(BaseModel):
items: List[Item]


@app.post("/analyze")
def analyze(batch: Batch):
results: List[Dict[str, Any]] = []
for it in batch.items:
if it.kind == "equation":
results.append({"block_id": it.block_id, "alt_text": "Equation", "latex": "E=mc^2"})
elif it.kind in {"figure","chart"}:
results.append({"block_id": it.block_id, "alt_text": "A sample chart with decreasing loss", "chart_struct": None})
elif it.kind == "table":
results.append({"block_id": it.block_id, "alt_text": "A table", "ocr_table": None})
else:
results.append({"block_id": it.block_id, "alt_text": None})
return {"results": results}



