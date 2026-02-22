from archipy.models.dtos.base_dtos import BaseDTO


class GetEmailByUsernameInputDTO(BaseDTO):
    username: str
