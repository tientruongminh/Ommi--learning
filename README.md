# README.md
# Sprint 1 — Docling + VisionAgent Deployment (Monorepo Skeleton)


## 1) Start stack
```bash
cp .env.example .env
make up
```


## 2) Upload & parse
```bash
# Upload a PDF/DOCX/PPTX
curl -F file=@sample.pdf http://localhost:8000/ingest/upload
# Use the returned document_id
curl -X POST http://localhost:8000/ingest/parse -H 'Content-Type: application/json' \
-d '{"document_id":"<DOC_ID>"}'


# Fetch unified outputs
curl http://localhost:8000/ingest/unified/<DOC_ID>?format=json -o unified.json
curl http://localhost:8000/ingest/unified/<DOC_ID>?format=md -o unified.md
```


## 3) Local vs S3/MinIO
- **Local mode (default)**: ảnh/outputs nằm ở `./data/*` và được share qua volume cho `vision-agent`.
- **S3/MinIO mode**: đặt `MODE=s3` + cấu hình `MINIO_*`, thay `image_uri` thành `s3://...`; VisionAgent có thể dùng SDK S3 để đọc ảnh.


## 4) Swap mock VisionAgent
Thay `services/vision-agent/app/main.py` bằng code model thật (captioning, chart/table/equation). Giữ nguyên **contract** `/analyze` để không ảnh hưởng ingest-api.


## 5) Next steps (Sprint 2)
- Thay `docling_adapter` bằng Docling thật, map đầy đủ `lines/styles`.
- Thêm phát hiện inline math chuẩn (regex + Heuristics).
- Golden tests + Prometheus metrics.