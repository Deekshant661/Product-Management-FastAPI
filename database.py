import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

#We use sessionlocal to access the database.
#how do we create an object of sessionlocal?
#we just have to call the constructor of sessionmaker class and that will create the object for us.
db_url = os.environ.get("DATABASE_URL")
if not db_url:
    raise RuntimeError("DATABASE_URL is not set. Copy .env.example to .env and export it, e.g. postgresql://USER:PASSWORD@localhost:5432/fastdb")
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)