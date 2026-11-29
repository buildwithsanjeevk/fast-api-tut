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

2. Start the PostgreSQL database:

   ```bash
   docker compose up -d db
   ```

   The database is exposed on `localhost:15432`. The local development defaults are:

   - Database: `appdb`
   - Username: `appuser`
   - Password: `appsecret`

3. Start the API server:

   ```bash
   uv run fastapi dev main.py
   ```

   ```bash
   uv run uvicorn main:app --reload
   ```   

4. Visit the interactive API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). ReDoc is available at [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc).

On startup, the application checks the database connection and creates tables for the registered SQLAlchemy models if they do not already exist. Database connection status and executed SQL statements are logged to the console.

## Database configuration

The default connection URL is:

```text
postgresql+psycopg://appuser:appsecret@localhost:15432/appdb
```

To connect to a different database, set `DATABASE_URL` before starting the API:

```bash
export DATABASE_URL="postgresql+psycopg://user:password@localhost:5432/database"
```

The credentials in `docker-compose.yml` are for local development only. Use appropriate secret management and database credentials in other environments.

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

## Stop the database

Stop the Compose services while keeping the database volume and its data:

```bash
docker compose down
```


docker tag fast-api-tut:local buildwithsanjeev/fast-api-tut:0.1.0

docker tag fast-api-tut:local buildwithsanjeev/fast-api-tut:0.1.0
docker push buildwithsanjeev/fast-api-tut:0.1.0

docker buildx build --platform linux/amd64,linux/arm64 -t buildwithsanjeev/fast-api-tut:0.1.0 --push .


docker login -u buildwithsanjeev

docker buildx build \
  --platform linux/amd64,linux/arm64 \
  -t buildwithsanjeev/fast-api-tut:0.1.0 \
  --push .


  docker pull buildwithsanjeev/fast-api-tut:0.1.0