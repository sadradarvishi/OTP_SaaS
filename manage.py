import sys
import asyncio

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import uvicorn
from fastapi import FastAPI
from archipy.configs.base_config import BaseConfig

from src.configs.container import Container
from src.configs.config import config
from utils.broker import start as broker_start, stop as broker_stop
from contextlib import asynccontextmanager
from src.consumers import run_otp_consumer

BaseConfig.set_global(config)

@asynccontextmanager
async def lifespan(app: FastAPI):
    await broker_start()
    yield
    await broker_stop()
app = FastAPI(lifespan=lifespan)
container = Container()
container.wire()

from src.configs.dispatchers import routes, require_login

routes(app, require_login=require_login)

if __name__ == "__main__":
    if "consumer" in sys.argv:
        asyncio.run(run_otp_consumer(container))
    else:
        uvicorn.run("manage:app", host="0.0.0.0", port=8000)
