import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("./diabetes.csv")

# conn = mysql.connector.connect(
#     user='root', 
#     password="Vetri18@", 
#     database='test' )

engine = create_engine("mysql+mysqlconnector://root:Vetri18%40@localhost:3306/test")
                                    # Vetri@ password but @@ can't present 
df.to_sql("diabetes",con=engine,index=False,if_exists='replace')

print("done")