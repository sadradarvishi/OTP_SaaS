from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, Query, status

from src.models.dtos.auth.domain.auth_domain_interface_dto import AuthInputDTO
from src.logic.auth.auth_logic import AuthLogic
from src.configs.container import Container


router = APIRouter()


@router.post("/login/", status_code=status.HTTP_204_NO_CONTENT)
@inject
async def login(
    username: Annotated[str, Query()],
    logic: Annotated[AuthLogic, Depends(Provide[Container.auth_logic])]
) -> None:
    input_dto = AuthInputDTO(
        username=username
    )
    await logic.login(input_dto)