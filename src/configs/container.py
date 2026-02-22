from dependency_injector import containers, providers
from archipy.adapters.keycloak.adapters import KeycloakAdapter
from archipy.adapters.redis.adapters import AsyncRedisAdapter
from archipy.adapters.postgres.sqlalchemy.adapters import PostgresSQLAlchemyAdapter

from src.repository.user.user_repository import UserRepository
from src.repository.user.adapters.user_postgres_adapter import UserPostgresAdapter




class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "src.controllers.auth.auth_controller"
        ]
    )

    _postgres_adapter = providers.ThreadSafeSingleton(PostgresSQLAlchemyAdapter)

    keycloak_adapter = providers.ThreadSafeSingleton(KeycloakAdapter)

    _redis_adapter = providers.ThreadSafeSingleton(AsyncRedisAdapter)

    # User
    _user_postgres_adapter = providers.ThreadSafeSingleton(
        UserPostgresAdapter,
        adapter=_postgres_adapter
    )
    _user_repository = providers.ThreadSafeSingleton(
        UserRepository,
        postgres_adapter = _user_postgres_adapter
    )

    # Auth
    auth_logic = providers.ThreadSafeSingleton(
        user_repository=_user_repository
    )

