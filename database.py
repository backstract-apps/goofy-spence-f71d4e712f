

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ec5fb56734344691b3de141df25ea9ad-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYxNjQxMzksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4YmExLWQ4MDEtNzgzZi05YmI5LWM1ZjZjODZlNzg2MCJdfSwicnciOnsibnMiOlsiMDE5ZDhiYTEtZDgwMS03ODNmLTliYjktYzVmNmM4NmU3ODYwIl19fSwicmlkIjoiZjg5Njg1NDMtNGQ0NS00N2YxLWJiNGItYzZkZGMzZjM3MTllIn0.jj7dJqbF1t4UuhTwufJQU4STxlnegHS5uY3paCcwM5KpjFfb70JGL1JBLrMBQ9wi6DvDF16QOpVI67V57b_nDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

