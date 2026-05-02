

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-182903e48b574f41ad67de902eedf11d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3MjkxNTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlOGVhLTBiMDEtNzJlZi04ZWM0LTAyOWM2OWU5NmU1OSJdfSwicnciOnsibnMiOlsiMDE5ZGU4ZWEtMGIwMS03MmVmLThlYzQtMDI5YzY5ZTk2ZTU5Il19fSwicmlkIjoiNmMyOTVkOWEtOGFkNi00YzU5LWIzOWQtNTQ1NzFiNjQ2NTdmIn0.vDKuyYeZ0AZRIaYzBh13v6Vdwl5lfZLAT6Pgk5E3MmNv2T0xF9eRWZH7P20Wt3_f2cTqWmQTXczoMQCCp1fgBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

