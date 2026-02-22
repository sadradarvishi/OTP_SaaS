from utils.keycloack_utils import KeycloakUtils
from fastapi import FastAPI, Depends

from src.controllers.auth import auth_controller

require_login = KeycloakUtils.async_fastapi_auth()


def routes(app: FastAPI, require_login) -> None:
    app.include_router(
        router=auth_controller.router,
        prefix="/api/v1/auth/",
        tags=["Authentication"],
        dependencies=[Depends(require_login)],
    )