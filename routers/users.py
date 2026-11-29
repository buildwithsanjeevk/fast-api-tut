from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

router = APIRouter(prefix="/users", tags=["users"])

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str

users_db: list[UserOut] = [
    UserOut(id=1, username="john_doe", email="john.doe@example.com")
]

@router.get("/", response_model=list[UserOut])
def get_users() -> list[UserOut]:
    """
    Retrieve a list of all users.

    Returns:
        list: A list of UserOut objects representing the users.
    """
    return users_db

@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int) -> UserOut:
    """
    Retrieve a user by their ID.

    Args:
        user_id (int): The ID of the user to retrieve.

    Returns:
        UserOut: The user object corresponding to the provided ID.

    Raises:
        HTTPException: If the user with the specified ID is not found.
    """
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@router.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user:UserCreate) -> UserOut:
    """
    Create a new user.

    Args:
        user (UserCreate): The user data to create a new user.

    Returns:
        UserOut: The newly created user object.
    """
    new_user_id = len(users_db) + 1
    new_user = UserOut(id=new_user_id, username=user.username, email=user.email)
    users_db.append(new_user)
    return new_user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int) -> None:
    """
    Delete a user by their ID.

    Args:
        user_id (int): The ID of the user to delete.

    Raises:
        HTTPException: If the user with the specified ID is not found.
    """
    for index, user in enumerate(users_db):
        if user.id == user_id:
            del users_db[index]
            return
    raise HTTPException(status_code=404, detail="User not found")