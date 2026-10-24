import pandas as pd
from sqlalchemy import create_engine

DB_URL = ""
engine = create_engine(DB_URL)

# Проверка количества записей по магазинам
df_summary = pd.read_sql(
    """
    SELECT brand_store, COUNT(*) as total_records, MAX(price_date) as last_date 
    FROM products 
    GROUP BY brand_store;
""",
    engine,
)

print(df_summary)