DOCKERHUB_USER ?= buildwithsanjeev
IMAGE_NAME ?= fast-api-tut
IMAGE_TAG ?= 0.1.0
PLATFORMS ?= linux/amd64,linux/arm64

IMAGE_REPOSITORY := $(DOCKERHUB_USER)/$(IMAGE_NAME)
IMAGE := $(IMAGE_REPOSITORY):$(IMAGE_TAG)
LATEST_IMAGE := $(IMAGE_REPOSITORY):latest

.PHONY: db-revision db-migrate db-downgrade docker-build docker-publish

db-revision:
	@if [ -z "$(MESSAGE)" ]; then echo "Usage: make db-revision MESSAGE='describe the change'"; exit 1; fi
	@next=$$(uv run python -c 'from pathlib import Path; ids = [int(path.name.split("_", 1)[0]) for path in Path("migrations/versions").glob("[0-9]*_*.py") if path.name.split("_", 1)[0].isdigit()]; print(f"{max(ids, default=0) + 1:04d}")') && uv run alembic revision --autogenerate --rev-id "$$next" -m "$(MESSAGE)"

db-migrate:
	uv run alembic upgrade head

db-downgrade:
	uv run alembic downgrade -1

docker-build:
	docker buildx build --load --tag $(IMAGE_NAME):local .

docker-publish:
	docker login --username $(DOCKERHUB_USER)
	docker buildx build --platform $(PLATFORMS) --tag $(IMAGE) --tag $(LATEST_IMAGE) --push .
