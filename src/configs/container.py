from dependency_injector import containers, providers
from archipy.adapters.keycloak.adapters import KeycloakAdapter
from archipy.adapters.redis.adapters import AsyncRedisAdapter
from archipy.adapters.postgres.sqlalchemy.adapters import AsyncPostgresSQLAlchemyAdapter

from src.repository.user.user_repository import UserRepository
from src.repository.auth.auth_repository import AuthRepository
from src.repository.user.adapters.user_postgres_adapter import UserPostgresAdapter
from src.repository.auth.adapters.auth_email_adapter import AuthEmailAdapter
from src.logic.auth.auth_logic import AuthLogic
from src.logic.user.user_logic import UserLogic


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "src.controllers.auth.auth_controller",
            "src.controllers.user.user_controller",
        ]
    )

    _postgres_adapter = providers.ThreadSafeSingleton(AsyncPostgresSQLAlchemyAdapter)

    keycloak_adapter = providers.ThreadSafeSingleton(KeycloakAdapter)

    _redis_adapter = providers.ThreadSafeSingleton(AsyncRedisAdapter)

    # User
    _user_postgres_adapter = providers.ThreadSafeSingleton(
        UserPostgresAdapter,
        adapter=_postgres_adapter
    )
    _user_repository = providers.ThreadSafeSingleton(
        UserRepository,
        postgres_adapter=_user_postgres_adapter
    )
    user_logic = providers.ThreadSafeSingleton(
        UserLogic,
        repository=_user_repository,
    )

    # Auth
    _auth_email_adapter = providers.ThreadSafeSingleton(
        AuthEmailAdapter,
    )
    _auth_repository = providers.ThreadSafeSingleton(
        AuthRepository,
        email_adapter=_auth_email_adapter
    )
    auth_logic = providers.ThreadSafeSingleton(
        AuthLogic,
        user_repository=_user_repository,
        auth_repository=_auth_repository,
    )
