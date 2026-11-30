from sqlite3 import Connection

from sqlalchemy import create_engine, event
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session, sessionmaker


def register_sqlite_catalog_lower(connection: Connection, _record: object) -> None:
    connection.create_function("catalog_lower", 1, str.lower, deterministic=True)


def create_session_factory(database_url: str) -> sessionmaker[Session]:
    url = make_url(database_url)
    if url.drivername in {"postgres", "postgresql"}:
        url = url.set(drivername="postgresql+psycopg")
    engine = create_engine(url, pool_pre_ping=True)
    if url.get_backend_name() == "sqlite":
        event.listen(engine, "connect", register_sqlite_catalog_lower)
    return sessionmaker(engine, expire_on_commit=False)
