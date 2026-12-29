import os
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool
from dotenv import load_dotenv

load_dotenv()

pool = ConnectionPool(
    conninfo=os.environ["DB_URL"],
    kwargs={"row_factory": dict_row},
    min_size=2,
    max_size=10,
    open=False
)

def get_conn():
    with pool.connection() as conn:
        yield conn