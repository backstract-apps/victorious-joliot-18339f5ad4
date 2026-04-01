

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e7df9e669c8f443b99c382e721f37411-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwNTA0MDQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0OTNmLTlkMDEtN2YwNi1hZjc0LTBiZTVmOWE4YTgzNyJdfSwicnciOnsibnMiOlsiMDE5ZDQ5M2YtOWQwMS03ZjA2LWFmNzQtMGJlNWY5YThhODM3Il19fSwicmlkIjoiODRjNDc5YmMtYjY1NC00ZDc5LTk3NmYtMWQzZTNjMmQxYTA4In0.dO4yPqafl_gfqhsq7ZfUq52xl4z3tpH0zIppJdeZNIFswF3woMrFPHEbp0RCPRxw19Ecg7iMfV3PcfKS5l6yAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

