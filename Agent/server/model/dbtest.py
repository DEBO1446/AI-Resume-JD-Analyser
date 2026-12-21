from sqlalchemy import create_engine,text
from dotenv import load_dotenv
import os
load_dotenv()
class EnvError(Exception):
    pass
dbrl=os.getenv("test")
if not dbrl:
   raise EnvError("key not provided : db")

db_conncetion=create_engine(dbrl,pool_pre_ping=True,echo=False)

with db_conncetion.connect() as conn:
    print(conn.execute(text("select 1")).scalar())