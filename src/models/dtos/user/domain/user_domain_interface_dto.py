from uuid import UUID
from datetime import datetime

from archipy.models.dtos.base_dtos import BaseDTO


class GetEmailByUsernameInputDTO(BaseDTO):
    username: str


class SearchUsersInputDTO(BaseDTO):
    username: str | None = None


class SearchUsersItemDTO(BaseDTO):
    user_uuid: UUID
    username: str
    email: str
    created_at: datetime


class SearchUsersOutputDTO(BaseDTO):
    items: list[SearchUsersItemDTO]
    total_count: int
