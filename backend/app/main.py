import logging
import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import Response

from app.api.api_v1 import api_router
from app.core.config import settings

logging.basicConfig(
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.app_name,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

if settings.frontend_origin == "*":
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.frontend_origin],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


@app.middleware("http")
async def log_requests(request: Request, call_next) -> Response:
    start_time = time.time()
    logger.info("Started %s %s", request.method, request.url.path)
    response = await call_next(request)
    duration = (time.time() - start_time) * 1000
    logger.info(
        "Completed %s %s -> %s in %.2fms",
        request.method,
        request.url.path,
        response.status_code,
        duration,
    )
    return response


@app.get("/")
def root():
    return {
        "message": "Hackathon API is running",
        "docs": "/docs",
        "openapi": "/openapi.json",
        "api": "/api/v1"
    }


@app.get("/health")
@app.get("/health/")
def health_check():
    return {"status": "ok", "service": "hackathon-api"}


@app.get("/api/v1")
@app.get("/api/v1/")
def api_info():
    return {
        "version": "v1",
        "endpoints": {
            "create_request": "POST /api/v1/requests"
        }
    }


app.include_router(api_router)

