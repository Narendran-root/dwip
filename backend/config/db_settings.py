from app.core.config import get_settings


def get_database_url() -> str:
    return get_settings().sqlalchemy_database_url
