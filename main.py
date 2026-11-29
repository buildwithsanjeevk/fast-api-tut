from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from routers import users

app = FastAPI()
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