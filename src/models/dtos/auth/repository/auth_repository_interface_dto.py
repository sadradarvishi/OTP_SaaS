from archipy.models.dtos.base_dtos import BaseDTO


class SendOTPByEmailCommandDTO(BaseDTO):
    email: str
    otp: str
