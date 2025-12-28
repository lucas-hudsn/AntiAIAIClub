from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Setup the database URL (SQLite file)
SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

# 2. Create the engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Create a session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the Base class (THIS IS WHAT IS MISSING OR MISSPELLED)
Base = declarative_base()
