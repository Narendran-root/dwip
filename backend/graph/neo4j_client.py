from neo4j import GraphDatabase
from neo4j.exceptions import Neo4jError, ServiceUnavailable

from app.core.config import get_settings


class Neo4jClient:
    def __init__(self) -> None:
        settings = get_settings()
        self.driver = GraphDatabase.driver(settings.neo4j_uri, auth=(settings.neo4j_user, settings.neo4j_password))

    def close(self) -> None:
        self.driver.close()

    def execute_write(self, query: str, parameters: dict) -> list[dict]:
        try:
            with self.driver.session() as session:
                result = session.run(query, parameters)
                return [record.data() for record in result]
        except (Neo4jError, ServiceUnavailable) as exc:
            raise ConnectionError(str(exc)) from exc
