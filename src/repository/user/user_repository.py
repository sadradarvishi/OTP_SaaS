from src.repository.user.adapters.user_postgres_adapter import UserPostgresAdapter

from src.models.dtos.user.repository.user_repository_interface_dto import (
    GetEmailByUsernameQueryDTO,
    GetEmailByUsernameResponseDTO,
    SearchUsersQueryDTO,
    SearchUsersResponseDTO,
)


class UserRepository:
    def __init__(self, postgres_adapter: UserPostgresAdapter):
        self._postgres_adapter = postgres_adapter

    async def get_email_by_username(self, query_dto: GetEmailByUsernameQueryDTO) -> GetEmailByUsernameResponseDTO:
        return await self._postgres_adapter.get_email_by_username(query_dto=query_dto)

    async def search_users(self, query_dto: SearchUsersQueryDTO) -> SearchUsersResponseDTO:
        return await self._postgres_adapter.search_users(query_dto=query_dto)
