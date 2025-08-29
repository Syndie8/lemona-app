.PHONY: dev-up dev-down migrate seed worker test clean

dev-up:
	cd apps/server && docker-compose up -d

dev-down:
	cd apps/server && docker-compose down

migrate:
	cd apps/server && alembic upgrade head

seed:
	cd apps/server && python scripts/seed.py

worker:
	cd apps/server && celery -A worker.celery_app worker --loglevel=info

test:
	cd apps/server && pytest
	cd apps/mobile && npm test

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
