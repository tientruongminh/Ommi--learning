# services/ingest-api/app/vision_client.py
import os
import httpx
from typing import List, Dict, Any


VISION_AGENT_URL = os.getenv("VISION_AGENT_URL", "http://localhost:8001")


async def analyze_blocks(jobs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
if not jobs:
return []
async with httpx.AsyncClient(timeout=60) as client:
r = await client.post(f"{VISION_AGENT_URL}/analyze", json={"items": jobs})
r.raise_for_status()
return r.json().get("results", [])