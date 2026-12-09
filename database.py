from sqlalchemy import create_engine
from sqlalchemy_utils import create_database , database_exists
from sqlalchemy.orm import sessionmaker , declarative_base
URL = "mysql+pymysql://mustanser:szabist@localhost:3306/Student_portal"

engine = create_engine(URL)
if not  database_exists (engine.url):
    create_database(engine.url)
Base = declarative_base()

Sessionlocal = sessionmaker(autocommit=False,
                            autoflush=False,
                            bind=engine
                            )

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()

