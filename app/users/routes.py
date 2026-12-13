from fastapi import APIRouter, Depends, HTTPException, status
from app.users.schemas import *
from app.users.models import UsersModels
from app.core.database import get_db
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.core.security import create_access_token, get_current_user

router = APIRouter(tags=["login"], prefix="/login")

# ---------------------------------------------------------------------------- #
#                                 login section                                #
# ---------------------------------------------------------------------------- #


@router.post("")
async def users_login(request: UserLoginSchema, db: Session = Depends(get_db)):

    user = db.query(UsersModels).filter(
        UsersModels.username == request.username).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if not user.verify_password(request.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="username or password is incorrect")

    token = create_access_token(user.id)

    return JSONResponse(status_code=status.HTTP_200_OK,
                        content={"message": "Login successful",
                                 "user": {"id": user.id, "username": user.username, "role": user.role, "token": token}})


# ---------------------------------------------------------------------------- #
#                               register section                               #
# ---------------------------------------------------------------------------- #
@router.post("/register")
async def add_new_users(request: UserCreateSchema, db: Session = Depends(get_db)):

    user = db.query(UsersModels).filter(
        UsersModels.username == request.username).first()

    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")

    new_user = UsersModels(
        username=request.username,
        role="super_admin"
    )
    new_user.set_password(request.password)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return JSONResponse(status_code=status.HTTP_201_CREATED,
                        content={"message": "User created successfully",
                                 "user": {"id": new_user.id, "username": new_user.username, "role": new_user.role}})


@router.get("/me")
async def get_me(
    current_user = Depends(get_current_user)
):
    return current_user