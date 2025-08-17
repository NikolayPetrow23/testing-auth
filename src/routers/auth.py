from fastapi import APIRouter, Depends, HTTPException

from src.exceptions import (
    IncorrectEmailOrPasswordException, 
    IncorrectTokenException,
    TokenExpiredException, 
    UserAlreadyExistsException,
    UserIsNotPresentException
)
from src.services.auth import AuthService
from src.schemas.auth import (
    RefreshRequest, SUserRegister, 
    SUserAuth, TokenResponse
)
from src.utils.dependencies import get_current_user

router = APIRouter(prefix="")


@router.post("/register", status_code=201)
async def register_user(user_data: SUserRegister):
    try: 
        user_id = await AuthService.register(
            email=user_data.email, 
            password=user_data.password
        )
        return {"detail": "Пользователь успешно создан!", "user_id": user_id}
    except UserAlreadyExistsException as e:
        raise HTTPException(status_code=400, detail=e.detail)


@router.post("/login", response_model=TokenResponse, status_code=200)
async def authenticate_user(user_data: SUserAuth):
    try: 
        tokens: TokenResponse = await AuthService.authenticate(
            email=user_data.email, 
            password=user_data.password
        )
        return tokens
    except IncorrectEmailOrPasswordException as e:
        raise HTTPException(status_code=401, detail=e.detail)


@router.post("/refresh", response_model=TokenResponse, status_code=200)
async def refresh_token(refresh_data: RefreshRequest):
    try: 
        tokens: TokenResponse = await AuthService.refresh_token(
            refresh_token=refresh_data.refresh_token
        )
        return tokens
    except (
        IncorrectTokenException, 
        UserIsNotPresentException,
        TokenExpiredException
    ) as e:
        raise HTTPException(status_code=401, detail=e.detail)


@router.get("/me")
async def read_profile(current_user=Depends(get_current_user)):
    return {"id": current_user.id, "email": current_user.email}