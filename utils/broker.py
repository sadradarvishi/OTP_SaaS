import json
from typing import Any, Protocol

from aiokafka import AIOKafkaProducer

from src.configs.config import Settings

_producer: AIOKafkaProducer | None = None


async def start() -> None:
    """Create and start the Kafka producer. Call once at application startup."""
    global _producer
    settings = Settings()
    _producer = AIOKafkaProducer(bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS)
    await _producer.start()


async def stop() -> None:
    """Stop and close the Kafka producer. Call at application shutdown."""
    global _producer
    if _producer is not None:
        await _producer.stop()
        _producer = None


class DTOLike(Protocol):
    """Object that can be serialized via model_dump() (e.g. Pydantic BaseModel)."""

    def model_dump(self) -> dict[str, Any]: ...


def _encode_value(value: dict[str, Any] | bytes | DTOLike) -> bytes:
    if isinstance(value, bytes):
        return value
    if hasattr(value, "model_dump") and callable(getattr(value, "model_dump")):
        value = value.model_dump()
    return json.dumps(value).encode("utf-8")


def _encode_key(key: str | bytes | None) -> bytes | None:
    if key is None:
        return None
    if isinstance(key, bytes):
        return key
    return key.encode("utf-8")


async def publish(
        topic: str,
        message: dict[str, Any] | bytes,
        key: str | bytes | None = None,
) -> None:
    """
    Publish a message to a Kafka topic.
    Call this whenever you want to put something on the queue.

    Args:
        topic: Kafka topic name (e.g. EventTypes.OTP_GENERATION).
        message: dict (will be JSON-encoded) or raw bytes.
        key: Optional message key (string or bytes).
    """
    if _producer is None:
        raise RuntimeError("Broker not started. Call broker.start() at app startup.")
    await _producer.send_and_wait(
        topic,
        value=_encode_value(message),
        key=_encode_key(key),
    )
