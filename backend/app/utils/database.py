from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.base import Base
import os
from dotenv import load_dotenv
load_dotenv()

os.environ.setdefault("PGAPPNAME", "salespilot")
os.environ.setdefault("PGCLIENTENCODING", "UTF8")

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "client_encoding": "utf8",
        "application_name": "salespilot",
        "options": "-c lc_messages=C",
    },
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """获取数据库会话"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """初始化数据库"""
    Base.metadata.create_all(bind=engine)