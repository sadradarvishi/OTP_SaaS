from archipy.models.dtos.base_dtos import BaseDTO


class GetEmailByUsernameQueryDTO(BaseDTO):
    username: str


class GetEmailByUsernameResponseDTO(BaseDTO):
    email: str
