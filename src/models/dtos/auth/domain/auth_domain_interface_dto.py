from archipy.models.dtos.base_dtos import BaseDTO


class AuthInputDTO(BaseDTO):
    username: str


class AuthMessageDTO(BaseDTO):
    email: str


class CreateOTPInputDTO(BaseDTO):
    email: str