from archipy.adapters.postgres.sqlalchemy.adapters import PostgresSQLAlchemyAdapter
from archipy.models.entities.sqlalchemy.base_entities import BaseEntity


async def create_all_tables(adapter: PostgresSQLAlchemyAdapter) -> None:
    async with adapter.session_manager.engine.begin() as conn:
        await conn.run_sync(BaseEntity.metadata.create_all)


async def drop_all_tables(adapter: PostgresSQLAlchemyAdapter) -> None:
    async with adapter.session_manager.engine.begin() as conn:
        await conn.run_sync(BaseEntity.metadata.drop_all)