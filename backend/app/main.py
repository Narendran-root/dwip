from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import get_settings
from app.core.exceptions import register_exception_handlers
from app.core.logger import configure_logging, get_logger
from app.core.middleware import register_middleware
from app.db.session import async_session_factory
from app.services.auth_service import AuthService
from app.routers import admin, alerts, analytics, auth, cases, graph, health, intelligence, threats

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()
    logger.info("dwip_api_starting", environment=settings.environment)
    if settings.bootstrap_admin_email and settings.bootstrap_admin_password:
        async with async_session_factory() as session:
            created = await AuthService(session).create_bootstrap_admin(
                email=settings.bootstrap_admin_email,
                full_name=settings.bootstrap_admin_name,
                password=settings.bootstrap_admin_password,
            )
            if created is not None:
                logger.info("bootstrap_admin_created", email=created.email)
    yield
    logger.info("dwip_api_stopping", environment=settings.environment)


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    app = FastAPI(
        title=settings.project_name,
        version=settings.api_version,
        description="Dark Web Intelligence Platform API",
        lifespan=lifespan,
        docs_url="/docs" if settings.enable_docs else None,
        redoc_url="/redoc" if settings.enable_docs else None,
        openapi_url="/openapi.json" if settings.enable_docs else None,
    )

    register_middleware(app)
    register_exception_handlers(app)

    app.include_router(health.router)
    app.include_router(auth.router, prefix=settings.api_v1_prefix)
    app.include_router(admin.router, prefix=settings.api_v1_prefix)
    app.include_router(threats.router, prefix=settings.api_v1_prefix)
    app.include_router(intelligence.router, prefix=settings.api_v1_prefix)
    app.include_router(alerts.router, prefix=settings.api_v1_prefix)
    app.include_router(cases.router, prefix=settings.api_v1_prefix)
    app.include_router(graph.router, prefix=settings.api_v1_prefix)
    app.include_router(analytics.router, prefix=settings.api_v1_prefix)

    return app


app = create_app()
