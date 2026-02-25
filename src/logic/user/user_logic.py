from src.repository.user.user_repository import UserRepository
from src.models.dtos.user.domain.user_domain_interface_dto import SearchUsersInputDTO, SearchUsersOutputDTO
from src.models.dtos.user.repository.user_repository_interface_dto import SearchUsersQueryDTO


class UserLogic:
    def __init__(self, repository: UserRepository):
        self._repository = repository


    async def search_users(self, input_dto: SearchUsersInputDTO) -> SearchUsersOutputDTO:
        query_dto = SearchUsersQueryDTO.model_validate(input_dto)
        response = await self._repository.search_users(query_dto)
        return SearchUsersOutputDTO.model_validate(response)
