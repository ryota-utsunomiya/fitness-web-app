from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from config import settings


# データベースへの接続エンジン
engine = create_engine(settings.database_url)


# DB操作用のセッションを作る設定
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# テーブル定義の共通クラス
class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()