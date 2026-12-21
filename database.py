from sqlalchemy import create_engine #type: ignore
from sqlalchemy import text #type: ignore
from sqlalchemy.orm import sessionmaker, declarative_base #type:ignore
import os 
from dotenv import load_dotenv #type: ignore



load_dotenv()

url = os.getenv('URL')
print(url)


engine = create_engine(url)
# with engine.connect() as connection:
#     print("Succesfull, Connection ")
#     result = connection.execute(text("select Database()"))
#     table = connection.execute(text('select *from student'))
#     print(table.scalar())
#     row = result.mappings().all()
#     for r in row:
#         print(r)
Base = declarative_base()
print(Base.metadata.tables.keys())


SessionLocal = sessionmaker(bind  = engine,
                            autocommit=False,
                            autoflush = False
                            )

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
