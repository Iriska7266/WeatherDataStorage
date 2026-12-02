import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
from dotenv import load_dotenv
from typing import Generator

from src.ORM.raw_orm import Base


load_dotenv()
db_url = os.getenv("RAW_DB_URL", "")

try:
    psql_engine = create_engine(db_url)
    Base.metadata.create_all(psql_engine)
    Session = sessionmaker(psql_engine)
except Exception:
    raise ConnectionError("Incorrect DB URL!")

@contextmanager
def get_db() -> Generator:
    db = Session()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()