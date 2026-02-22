from archipy.adapters.base.sqlalchemy.adapters import SQLAlchemyFilterMixin
from archipy.adapters.postgres.sqlalchemy.adapters import AsyncBaseSQLAlchemyAdapter
from archipy.models.types import FilterOperationType
from sqlalchemy import select

from src.models.dtos.user.repository.user_repository_interface_dto import (
    GetEmailByUsernameQueryDTO,
    GetEmailByUsernameResponseDTO,
)
from src.models.entities.user.user_entity import UserEntity


class UserPostgresAdapter(SQLAlchemyFilterMixin):
    def __init__(self, adapter: AsyncBaseSQLAlchemyAdapter):
        self._adapter = adapter


    async def get_email_by_username(self, query_dto: GetEmailByUsernameQueryDTO) -> GetEmailByUsernameResponseDTO:
        query = (
            select(UserEntity)
            .where(UserEntity.username == query_dto.username)
        )

        user = (await self._adapter.execute(query)).scalar_one_or_none()

        return GetEmailByUsernameResponseDTO.model_validate(user)