from fastapi import HTTPException, status


class AuthException(HTTPException):
    status_code = 401
    detail = ""

    def __init__(self):
        super().__init__(status_code=self.status_code, detail=self.detail)


class UserAlreadyExistsException(AuthException):
    status_code = status.HTTP_409_CONFLICT
    detail = "Пользователь уже существует"


class IncorrectEmailOrPasswordException(AuthException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Неверная почта или пароль"


class InvalidTokenException(AuthException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Ошибка токена."


class TokenExpiredException(AuthException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Токен истек."


class TokenAbsentException(AuthException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Токен отсутствует."


class IncorrectTokenException(AuthException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Неверный формат токена."


class UserIsNotPresentException(AuthException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Пользователь не найден."