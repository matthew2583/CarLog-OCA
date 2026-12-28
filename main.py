import logging

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from auth_service.app import router as auth_router
from backend.routers import cars, records
from common.config import config
from common.logging_setup import setup_logging

setup_logging(config.LOG_LEVEL)
log = logging.getLogger("carlog")

api = FastAPI(title="CarLog API")
api.include_router(auth_router)
api.include_router(cars.router)
api.include_router(records.router)

app = FastAPI(title="CarLog")
app.mount("/api", api)
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

log.info("CarLog запущен")
