import mysql.connector
import pandas as pd
from typing import List
import re
conn = mysql.connector.connect(
    user='root',
    password="Password",
    database='DB Name'
)

cursor = conn.cursor()

def get_available_table_names()-> List[str]:
    cursor.execute(f"SHOW TABLES")
    tables = [table[0] for table in cursor.fetchall()]
    return tables

def get_table_info(table_name : str) -> str :
    cursor.execute(f"DESCRIBE {table_name}")
    rows = cursor.fetchall()
    return rows

def query_exec(query:str) -> pd.DataFrame | str:
    
    pattern = r"^\s*SELECT\b"
    if re.search(pattern, query, re.IGNORECASE):
        df = pd.read_sql(query,con=conn)
        return df
    else:
        cursor.execute(query)
        conn.commit()
        return "Rows affected: " + str(cursor.rowcount)
        
if __name__ == "__main__":
    cursor.close()
    conn.close()
