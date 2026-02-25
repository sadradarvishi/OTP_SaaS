from uuid import UUID
from datetime import datetime

from archipy.models.dtos.base_dtos import BaseDTO


class GetEmailByUsernameQueryDTO(BaseDTO):
    username: str


class GetEmailByUsernameResponseDTO(BaseDTO):
    email: str


class SearchUsersQueryDTO(BaseDTO):
    username: str | None = None


class SearchUsersItemDTO(BaseDTO):
    user_uuid: UUID
    username: str
    email: str
    created_at: datetime


class SearchUsersResponseDTO(BaseDTO):
    items: list[SearchUsersItemDTO]
    total_count: int
