import os

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy_utils import create_database, database_exists


# Credentials are supplied by the environment; never commit them to Git.
required_settings = ("DB_USER", "DB_PASSWORD")
missing_settings = [name for name in required_settings if not os.getenv(name)]

if missing_settings:
    missing = ", ".join(missing_settings)
    raise RuntimeError(
        f"Missing database environment variable(s): {missing}. "
        "Copy .env.example to .env, fill in your local values, then load it "
        "into your shell before starting the application."
    )

database_url = URL.create(
    drivername="mysql+pymysql",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME", "Student_portal"),
)

engine = create_engine(database_url, pool_pre_ping=True)

if not database_exists(engine.url):
    create_database(engine.url)

Base = declarative_base()

Sessionlocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()
