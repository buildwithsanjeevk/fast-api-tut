# FastAPI Tutorial

A FastAPI application backed by PostgreSQL. It demonstrates API routing, SQLAlchemy models and sessions, and user creation with hashed passwords.

## Requirements

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/)
- Docker with Docker Compose

## Run locally

From the project directory:

1. Install the project dependencies:

   ```bash
   uv sync
   ```

2. Create the local environment file:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` if needed. It is ignored by Git; do not commit real credentials.

3. Start the PostgreSQL database:

   ```bash
   docker compose up -d db
   ```

   The database is exposed on `localhost:5432`. The local development defaults are:

   - Database: `appdb`
   - Username: `appuser`
   - Password: `appsecret`

4. Apply database migrations:

   ```bash
   make db-migrate
   ```

   To undo the most recent migration, run `make db-downgrade`. Downgrading the current initial migration drops the `users` table and its data, so back up the database first.

5. Start the API server:

   ```bash
   uv run uvicorn main:app --reload
   ```

5. Visit the interactive API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). ReDoc is available at [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc).

The application checks the database connection at startup but does not modify the schema automatically.

The initial migration creates the users table. For a database that already has tables created by the previous `create_all()` startup, first verify its schema matches the initial migration, then baseline it with `uv run alembic stamp head`; this records the migration version without modifying table data.

To generate a numbered migration after changing SQLAlchemy models, start the database and run:

```bash
make db-revision MESSAGE="describe the schema change"
```

This autogenerates the next sequential revision file (for example, `0002_describe_the_schema_change.py`). Review the generated migration before applying it with `make db-migrate`.

## Database configuration

`config.py` uses `pydantic-settings` to load variables from `.env` locally and from the process environment in deployment. The example file contains the local defaults:

```text
APP_ENV=development
DATABASE_URL=postgresql+psycopg://appuser:appsecret@localhost:5432/appdb
SQL_ECHO=false
CORS_ALLOWED_ORIGINS=
```

Use the same variable names in Render's service environment settings; do not upload the local `.env` file. Set `APP_ENV=production` and `DATABASE_URL` to the Render database's internal connection URL. `SQL_ECHO` defaults to `false`; enable it only for local debugging. `CORS_ALLOWED_ORIGINS` is an optional comma-separated list of trusted browser origins and defaults to no cross-origin origins.

Production requires `DATABASE_URL`; the application exits during configuration if it is missing.

This application currently has no authentication. Deploy it only as a private/internal service until authentication and authorization are added. CORS is not an access-control mechanism.
User registration always assigns the regular user role; clients cannot choose their role or active status.

Run `alembic upgrade head` as a deployment pre-start/release command so schema changes are applied before new application instances serve traffic. Do not run migrations from the app lifespan. For an existing database created by the old startup `create_all()`, verify the schema first, then baseline once with `alembic stamp head` rather than running the initial migration against existing tables.

## API routes

All application routes are prefixed with `/api`.

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/index` | Returns a simple welcome response; useful as a basic health check. |
| `GET` | `/api/welcome` | Returns a welcome message. |
| `POST` | `/api/factorial/{number}` | Calculates the factorial for the supplied number. |
| `POST` | `/api/users/` | Creates a user. |
| `GET` | `/api/users/` | Lists users. |
| `GET` | `/api/users/{user_id}` | Retrieves a user by ID. |

Use `/docs` for the request and response schemas and to try the endpoints.
The user-list endpoint is paginated with `limit` (default 50, maximum 100) and `offset`.

## Build and publish the Docker image

Build a local image for the current machine:

```bash
make docker-build
```

Build and publish a multi-platform image to Docker Hub with one command. It prompts you to log in, then pushes both the versioned tag and `latest`:

```bash
make docker-publish
```

The default versioned image is `buildwithsanjeev/fast-api-tut:0.1.0`; the platforms are `linux/amd64,linux/arm64`. Override the version when publishing a new release:

```bash
make docker-publish IMAGE_TAG=0.1.1
```

Pull the published image with:

```bash
docker pull buildwithsanjeev/fast-api-tut:latest
```

## Stop the database

Stop the Compose services while keeping the database volume and its data:

```bash
docker compose down
```