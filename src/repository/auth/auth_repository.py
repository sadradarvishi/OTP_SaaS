from src.repository.auth.adapters.auth_email_adapter import AuthEmailAdapter
from src.models.dtos.auth.repository.auth_repository_interface_dto import SendOTPByEmailCommandDTO



class AuthRepository:
    def __init__(self, email_adapter: AuthEmailAdapter):
        self._email_adapter = email_adapter

    async def send_otp_by_email_command(self, command_dto: SendOTPByEmailCommandDTO) -> None:
        await self._email_adapter.send_otp_by_email(command_dto=command_dto)