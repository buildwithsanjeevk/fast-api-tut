import logging
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from config import settings
from database import engine
from routers import users

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    database_url = engine.url.render_as_string(hide_password=True)
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            logger.info("Database connected successfully: %s", database_url)
        yield
    except Exception:
        logger.exception("Application startup or shutdown failed")
        raise

app = FastAPI(lifespan=lifespan)
if settings.cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )

api_router = APIRouter(prefix="/api")


@api_router.get("/health/live", include_in_schema=False)
def liveness() -> dict[str, str]:
    return {"status": "ok"}


@api_router.get("/health/ready", include_in_schema=False)
def readiness() -> dict[str, str]:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        logger.exception("Readiness check failed")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc
    return {"status": "ready"}

@api_router.get("/index")
def read_root() -> dict[str, str]:
    """
    Return a welcome message for the API root.

    Use this endpoint as a health-check and to confirm that the API is running.
    """
    return {"Hello": "World"}

@api_router.get("/welcome")
def read_welcome() -> str:
    """
    Return a welcome message for the API.

    This endpoint can be used to greet users and provide a friendly message.
    """
    return "Welcome to the FastAPI application!"

@api_router.post("/factorial/{number}")
def calculate_factorial(number: int) -> dict[str, int]:
    """
    Calculate the factorial of a given number.

    Args:
        number (int): The number for which to calculate the factorial.

    Returns:
        dict: A dictionary containing the input number and its factorial.
    """
    if number < 0:
        return {"error": "Factorial is not defined for negative numbers."}
    
    factorial = 1
    for i in range(1, number + 1):
        factorial *= i
    
    return {"number": number, "factorial": factorial}

api_router.include_router(users.router)
app.include_router(api_router)