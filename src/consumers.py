import json
import logging

from aiokafka import AIOKafkaConsumer

from src.configs.container import Container
from src.configs.config import Settings
from src.models.dtos.auth.domain.auth_domain_interface_dto import AuthMessageDTO, CreateOTPInputDTO
from src.models.types.events import EventTypes

logger = logging.getLogger(__name__)


async def generate_otp_email(container: Container, data: AuthMessageDTO) -> None:
    auth_logic = container.auth_logic()
    input_dto = CreateOTPInputDTO.model_validate(data)
    await auth_logic.send_otp_email(input_dto)


async def run_otp_consumer(container: Container) -> None:
    """Run the Kafka consumer for otp.generation; blocks until shutdown."""
    settings = Settings()
    bootstrap = settings.KAFKA_BOOTSTRAP_SERVERS
    servers = [s.strip() for s in bootstrap.split(",")] if isinstance(bootstrap, str) else bootstrap

    consumer = AIOKafkaConsumer(
        EventTypes.OTP_GENERATION,
        bootstrap_servers=servers,
        group_id=settings.KAFKA_CONSUMER_GROUP,
    )
    await consumer.start()
    logger.info("OTP consumer started for topic %s, group %s", EventTypes.OTP_GENERATION, settings.KAFKA_CONSUMER_GROUP)

    try:
        async for msg in consumer:
            try:
                payload = json.loads(msg.value.decode("utf-8"))
                data = AuthMessageDTO.model_validate(payload)
                await generate_otp_email(container, data)
                await consumer.commit()
            except Exception as e:
                logger.exception("Error processing OTP message (offset=%s): %s", msg.offset, e)
                # Do not commit so the message can be redelivered
    finally:
        await consumer.stop()
        logger.info("OTP consumer stopped")
