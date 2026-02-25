from archipy.adapters.base.sqlalchemy.adapters import SQLAlchemyFilterMixin
from archipy.adapters.postgres.sqlalchemy.adapters import AsyncPostgresSQLAlchemyAdapter
from archipy.models.types import FilterOperationType
from sqlalchemy import select, func

from src.models.dtos.user.repository.user_repository_interface_dto import (
    GetEmailByUsernameQueryDTO,
    GetEmailByUsernameResponseDTO,
    SearchUsersQueryDTO,
    SearchUsersResponseDTO,
)
from src.models.entities.user.user_entity import UserEntity


class UserPostgresAdapter(SQLAlchemyFilterMixin):
    def __init__(self, adapter: AsyncPostgresSQLAlchemyAdapter):
        self._adapter = adapter

    async def search_users(self, query_dto: SearchUsersQueryDTO) -> SearchUsersResponseDTO:
        query = (
            select(UserEntity)
            .where(UserEntity.is_deleted.is_(False))
        )

        if query_dto.username:
            query = query.where(UserEntity.username.ilike(f"%{query_dto.username}%"))

        users = (await self._adapter.execute(query)).scalars().all()
        count_query = select(func.count()).select_from(query.subquery())
        total_count = (await self._adapter.execute(count_query)).scalar_one()

        return SearchUsersResponseDTO(items=users, total_count=total_count)

    async def get_email_by_username(self, query_dto: GetEmailByUsernameQueryDTO) -> GetEmailByUsernameResponseDTO:
        query = (
            select(UserEntity)
            .where(UserEntity.username == query_dto.username)
        )

        user = (await self._adapter.execute(query)).scalar_one_or_none()

        return GetEmailByUsernameResponseDTO.model_validate(user)
