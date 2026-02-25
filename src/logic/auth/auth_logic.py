import secrets
import string

from src.models.dtos.user.repository.user_repository_interface_dto import GetEmailByUsernameQueryDTO
from src.models.dtos.auth.domain.auth_domain_interface_dto import (
    AuthInputDTO,
    AuthMessageDTO,
    CreateOTPInputDTO
)
from src.models.dtos.auth.repository.auth_repository_interface_dto import SendOTPByEmailCommandDTO
from src.repository.user.user_repository import UserRepository
from src.repository.auth.auth_repository import AuthRepository
from utils.broker import publish
from src.models.types.events import EventTypes


class AuthLogic:
    def __init__(self, user_repository: UserRepository, auth_repository: AuthRepository):
        self._user_repository = user_repository
        self._auth_repository = auth_repository

    async def login(self, input_dto: AuthInputDTO) -> None:
        user = await self._user_repository.get_email_by_username(
            GetEmailByUsernameQueryDTO(username=input_dto.username)
        )

        message_dto = AuthMessageDTO(email=user.email)
        await publish(EventTypes.OTP_GENERATION, message_dto)

    def _create_otp(self, length: int = 6) -> str:
        alphabet = string.ascii_uppercase + string.digits
        return "".join(secrets.choice(alphabet) for _ in range(length))

    async def send_otp_email(self, input_dto: CreateOTPInputDTO) -> None:
        otp = self._create_otp()
        command_dto = SendOTPByEmailCommandDTO(email=input_dto.email, otp=otp)
        await self._auth_repository.send_otp_by_email_command(command_dto)