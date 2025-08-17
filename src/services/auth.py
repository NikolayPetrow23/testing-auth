import datetime
from jose import JWTError, jwt
from src.dao.users import UserDAO
from src.exceptions import (
    IncorrectEmailOrPasswordException,
    IncorrectTokenException, 
    TokenExpiredException,
    UserAlreadyExistsException,
    UserIsNotPresentException
)
from src.schemas.auth import TokenResponse
from src.utils.jwt_handler import create_access_token, create_refresh_token
from src.utils.security import get_password_hash, verify_password
from src.config import settings


class AuthService:
    @staticmethod
    async def register(email: str, password: str) -> int:
        existing_user = await UserDAO.find_one_or_none(email=email)
        if existing_user:
            raise UserAlreadyExistsException
        hashed_password = get_password_hash(password)
        user_id: int = await UserDAO.add_data(
            email=email, 
            hashed_password=hashed_password
        )
        return user_id
    

    @staticmethod
    async def authenticate(email: str, password: str) -> TokenResponse:
        user = await UserDAO.find_one_or_none(email=email)
        if user and verify_password(password, user.hashed_password):
            user_id = str(user.id)
            access_token = create_access_token({"sub": user_id})
            refresh_token = create_refresh_token({"sub": user_id})
            return TokenResponse(
                access_token=access_token,
                refresh_token=refresh_token
            )
        raise IncorrectEmailOrPasswordException

    
    @staticmethod
    async def refresh_token(refresh_token: str) -> TokenResponse:
        try:
            payload = jwt.decode(
                refresh_token,
                settings.config.JWT_REFRESH_SECRET_KEY,
                algorithms=[settings.config.ALGORITHM]
            )
            user_id: int = int(payload.get("sub"))
            exp: int = payload.get("exp")

            if not user_id or not exp:
                raise IncorrectTokenException
            
            user = await UserDAO.find_one_or_none(id=user_id)
            
            if not user:
                raise UserIsNotPresentException

            if datetime.datetime.now().timestamp() > exp:
                raise TokenExpiredException

        except JWTError:
            raise IncorrectTokenException

        access_token = create_access_token({"sub": user_id})
        refresh_token = create_refresh_token({"sub": user_id})

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token
        )

