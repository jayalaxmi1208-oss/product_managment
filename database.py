from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "mysql+pymysql://root:jaya1208Jaya@localhost:3306/fastapiproject"
engine = create_engine(db_url)
Sessionlocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)