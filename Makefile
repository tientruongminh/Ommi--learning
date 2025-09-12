# Makefile
.PHONY: up down logs ingest demo clean


up:
docker compose up -d --build
docker compose ps


logs:
docker compose logs -f --tail=200


down:
docker compose down -v


clean: down
rm -rf data/* minio-data/*


ingest:
@echo "Upload a PDF via: curl -F file=@sample.pdf http://localhost:8000/ingest/upload"