from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
DB_URL = "mysql+pymysql://root:Khanh2409%40@localhost:3306/inventory_db"
engine = create_engine(DB_URL)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()