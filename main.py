from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from routers import users
import models
from contextlib import asynccontextmanager
import logging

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
            connection.exec_driver_sql("SELECT 1")
            logger.info("Database connected successfully: %s", database_url)
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables are ready")
        yield
    except Exception:
        logger.exception("Database connection or table initialization failed")
        raise




app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

api_router =APIRouter(prefix="/api")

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