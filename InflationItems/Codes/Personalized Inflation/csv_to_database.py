
import glob
import os
import re
import pandas as pd
from sqlalchemy import create_engine

# Твоя строка подключения к Supabase
DB_URL = "postgresql://postgres.kztxjlbtpmozcivourxx:AI201_Fall2026@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"


# Подключаемся к облачной базе
engine = create_engine(DB_URL)

csv_files = glob.glob("*.csv")
print(f"Найдено файлов для загрузки: {len(csv_files)}")

for file in csv_files:
    filename = os.path.basename(file)

    try:
        # Читаем CSV
        df = pd.read_csv(file, sep=";", encoding="utf-8")

        # Настраиваем основные 4 колонки
        if df.shape[1] >= 4:
            df = df.iloc[:, :4]
            df.columns = [
                "product_name",
                "price",
                "category_id",
                "subcategory_id",
            ]

        # Форматируем цену (запятую на точку)
        df["price"] = (
            df["price"]
            .astype(str)
            .str.replace(",", ".")
            .str.extract(r"(\d+\.?\d*)")[0]
        )
        df["price"] = pd.to_numeric(df["price"], errors="coerce")

        # Извлекаем бренд и дату из имени файла
        match = re.search(r"([A-Za-z0-9]+)-(\d{4}-\d{2}-\d{2})", filename)
        if match:
            df["brand_store"] = match.group(1)
            df["price_date"] = match.group(2)

        df["price_date"] = pd.to_datetime(df["price_date"]).dt.date
        # Отправляем в Supabase
        df.to_sql("products", engine, if_exists="append", index=False)
        print(f"✅ Успешно загружен в облако: {filename}")

    except Exception as e:
        print(f"❌ Ошибка в {filename}: {e}")

print("\n🎉 Все файлы отправлены в единую базу данных Supabase!")
