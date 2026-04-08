from sqlalchemy import create_engine
from agents.core.config import DB_USER, DB_PASS, DB_NAME, DB_HOST

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:5432/{DB_NAME}",
    pool_size=5,
    max_overflow=10
)