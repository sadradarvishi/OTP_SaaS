from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, Query, status

from src.models.dtos.user.domain.user_domain_interface_dto import SearchUsersInputDTO, SearchUsersOutputDTO
from src.logic.user.user_logic import UserLogic
from src.configs.container import Container


router = APIRouter()


@router.get("/", status_code=status.HTTP_200_OK)
@inject
async def search_users(
    logic: Annotated[UserLogic, Depends(Provide[Container.user_logic])],
    username: Annotated[str | None, Query()] = None,
) -> SearchUsersOutputDTO:
    input_dto = SearchUsersInputDTO(
        username=username,
    )

    return await logic.search_users(input_dto)