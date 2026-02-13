from fastapi import APIRouter
from models import User
from typing import List

router = APIRouter(prefix="/users", tags=["users"])

fake_users_db = {}

@router.post("/", response_model=User, summary="Create a new user", response_description="The created user profile")
def create_user(user: User):
    """Create a new user profile. Email must be unique."""
    for existing_user in fake_users_db.values():
        if existing_user.email == user.email:
            return {"error": "Email already registered"}
    user.id = len(fake_users_db) + 1
    fake_users_db[user.id] = user
    return user

@router.put("/{user_id}", response_model=User, summary="Update a user", response_description="The updated user profile")
def update_user(user_id: int, user: User):
    """Update an existing user profile by ID."""
    if user_id not in fake_users_db:
        return {"error": "User not found"}
    user.id = user_id
    fake_users_db[user_id] = user
    return user

@router.delete("/{user_id}", summary="Delete a user", response_description="Result of delete operation")
def delete_user(user_id: int):
    """Delete a user profile by ID."""
    if user_id in fake_users_db:
        del fake_users_db[user_id]
        return {"result": "User deleted"}
    return {"error": "User not found"}
