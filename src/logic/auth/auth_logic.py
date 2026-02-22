from src.models.dtos.auth.domain.auth_domain_interface_dto import AuthInputDTO
from src.models.dtos.user.repository.user_repository_interface_dto import GetEmailByUsernameQueryDTO
from src.repository.user.user_repository import UserRepository


class AuthLogic:
    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    async def login(self, input_dto: AuthInputDTO) -> None:
        user = await self._user_repository.get_email_by_username(
            GetEmailByUsernameQueryDTO(username=input_dto.username)
        )

        '''Handle publishing otp here'''
