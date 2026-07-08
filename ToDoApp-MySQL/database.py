from sqlalchemy import create_engine    
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL='mysql+pymysql://root:password@127.0.0.1:3306/todoapplicationdatabase'
#whenever App runs SQLAlchemy finds todos.db and perform operations on it  
# sqlalchemy is the translator between python and sql (convert python script to sql commands)
# sqlite is the simplest database
engine=create_engine(SQLALCHEMY_DATABASE_URL)
# engine here is connector between python and database whenever operations like select,insert,     update,delete,create,read engine helps do that 
# 'check_same_thread':False it means "Only the thread that created the connection can use it."


SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
#session means When you create:db = SessionLocal():-SQLAlchemy creates one session object.That session can work with all tables.

Base=declarative_base()
# Create a special parent class that SQLAlchemy can use to recognize database tables
