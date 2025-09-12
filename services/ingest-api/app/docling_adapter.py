# services/ingest-api/app/docling_adapter.py
# NOTE: Replace placeholder with actual Docling calls
from typing import Dict, Any


def parse_document(path: str) -> Dict[str, Any]:
"""Return minimal docling-like structure for Sprint 1 demo.
In production, call Docling and map to this schema.
"""
# Fake 1-page with a text and a figure block for illustration
return {
"pages": [
{
"page": 1,
"width": 1240,
"height": 1754,
"blocks": [
{"id":"b1","type":"text","bbox":[80,120,1160,260],
"text":"Gradient descent minimizes J(θ)."},
{"id":"b2","type":"figure","bbox":[160,320,1080,820],
"caption":"Figure 1: Loss curve."}
]
}
]
}