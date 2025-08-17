from src.dao.base import BaseDAO
from src.models.users import User


class UserDAO(BaseDAO):
    model = User
