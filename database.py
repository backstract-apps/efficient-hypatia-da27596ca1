

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d18ecd1f645b467ab4f4242eeb974704-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjczMzM3MTQsInAiOnsicm9hIjp7Im5zIjpbImJjZDgzMmVhLWY4NDItNDFiOS1iNDJmLTdhNWQyMzc3NDRjYiJdfSwicnciOnsibnMiOlsiYmNkODMyZWEtZjg0Mi00MWI5LWI0MmYtN2E1ZDIzNzc0NGNiIl19fSwicmlkIjoiN2M2Mjg0YjAtMzVhMC00MmNkLTlhZjQtZmJhOTgwNDJjMDI1In0.E7fPsqALXuj3gQ0UaZFGzoI25CKEZZ46EkQ37wg35XglbuqjjZhKLdcikIZJ4QUtjXgKLTxozhjweVprYTaBAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

