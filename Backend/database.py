from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# PostgreSQL connection info
USER = 'postgres'               # PostgreSQL username
PASSWORD = 'postgres'       # PostgreSQL password
HOST = 'localhost'              # server
PORT = 5432                     # default PostgreSQL port
DATABASE = 'ITS_BOUHJAR'       # your database

DATABASE_URL = f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ---------- DATABASE SESSION ----------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
