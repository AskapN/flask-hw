import atexit
import os
from dotenv import load_dotenv

from sqlalchemy import create_engine, DateTime, Integer, String, func, Column
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_DB = os.getenv("POSTGRES_DB")
POSTGRES_HOST = os.getenv("POSTGRES_HOST")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT"))

PG_DSN = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"

engine = create_engine(PG_DSN)
Base = declarative_base()
Base.metadata.bind = engine
Session = sessionmaker(bind=engine)


class Adv(Base):
    __tablename__ = 'advertisements'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False, unique=True)
    body = Column(String(1000), nullable=False)
    user = Column(String(100), nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    @property
    def dict(self):
        return {'id': self.id,
                'user': self.user,
                'title': self.title,
                'body': self.body,
                'created_at': self.created_at
                }

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
atexit.register(engine.dispose)


