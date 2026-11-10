from pathlib import Path
import os
import pandas as pd
import psycopg2

# Путь к папке с готовыми CSV файлами
# Скрипт ищет все CSV-файлы в проекте
BASE_DIR = Path(__file__).resolve().parent


def get_db_connection():
    """Устанавливает соединение с PostgreSQL Neon.tech."""
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require",
    )


def import_csv_files_to_db():
    # Находим все CSV файлы в папках проекта
    csv_files = list(BASE_DIR.glob("**/*.csv"))

    if not csv_files:
        print("CSV-файлы для импорта не найдены.")
        return

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        for csv_path in csv_files:
            print(f"Читаем файл: {csv_path.name}...")

            # Загружаем CSV с учетом кодировки utf-8-sig
            df = pd.read_csv(csv_path, encoding="utf-8-sig")

            for _, row in df.iterrows():
                # Получаем значения по колонкам (или по индексам, если имена отличаются)
                # Подстраиваем под структуру таблицы products
                product_name = str(
                    row.get("name", row.get("product_name", ""))
                )
                price = float(row.get("price", 0.0))
                category_id = row.get("category_id", None)
                subcategory_id = row.get("subcategory_id", None)
                brand_store = str(row.get("store", row.get("brand_store", "LensMarket")))
                price_date = str(
                    row.get("date", row.get("price_date", ""))
                )

                insert_query = """
                INSERT INTO products (product_name, price, category_id, subcategory_id, brand_store, price_date)
                VALUES (%s, %s, %s, %sЕсли вам **категорически запрещено изменять исходный код парсера**, вам **не нужно вносить в него никаких правок**. 

Вместо редактирования чужого файла используется архитектура с **отдельным скриптом-загрузчиком (Uploader)**. Исходный парсер продолжит выполнять свою работу и сохранять `.csv` файл в папку `Datas`, а ваш новый отдельный скрипт будет сразу подхватывать свежий `.csv` файл и отправлять данные из него в базу **PostgreSQL (Neon.tech)**.

---

### Архитектура решения

1. **Исходный скрипт парсера** заставлять работать «как есть» (генерирует `.csv` файл).
2. **Отдельный файл `upload_csv_to_postgres.py`** читает созданные `.csv` файлы из папки `Datas` и загружает их в PostgreSQL.
3. **GitHub Actions** запускает их по очереди: сначала парсер, затем скрипт загрузки.

---

### Шаг 1. Создайте отдельный файл `upload_csv_to_postgres.py`

Создайте в корне проекта новый Python-файл с именем `upload_csv_to_postgres.py` и вставьте в него этот код:

```python
from pathlib import Path
from datetime import datetime
import os
import pandas as pd
import psycopg2

# Определение папки с данными
_PARTS = Path(__file__).resolve().parent.parts
try:
    _ROOT = _PARTS.index("InflationItems")
    DATA_DIR = Path(*_PARTS[:_ROOT + 1], "Datas")
except ValueError:
    DATA_DIR = Path("Datas")

def upload_to_postgres():
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Находим все CSV файлы, созданные сегодня
    csv_files = list(DATA_DIR.rglob(f"*{today}.csv"))
    if not csv_files:
        # Если файлы с датой не найдены, ищем любые CSV в папке Datas
        csv_files = list(DATA_DIR.rglob("*.csv"))

    if not csv_files:
        print("CSV-файлы в папке Datas не найдены.")
        return

    # Подключение к PostgreSQL (Neon.tech)
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require"
    )
    cursor = conn.cursor()

    insert_query = """
    INSERT INTO products (product_name, price, category_id, subcategory_id, brand_store, price_date)
    VALUES (%s, %s, %s, %s, %s, %s);
    """

    for csv_file in csv_files:
        print(f"Загрузка файла {csv_file.name} в PostgreSQL...")
        df = pd.read_csv(csv_file)

        # Проходим по всем строчкам файла CSV
        for _, row in df.iterrows():
            # Извлекаем значения из структуры COICOP/CSV
            product_name = row.get("item_name") or row.get("product_name") or row.get("title")
            price = float(row.get("price", 0.0))
            category_id = 6  # Код категории (06 - Health)
            subcategory_id = 613102  # Код подкатегории
            brand_store = str(row.get("store", "LensMarket"))

            cursor.execute(insert_query, (
                product_name,
                price,
                category_id,
                subcategory_id,
                brand_store,
                today
            ))

    conn.commit()
    cursor.close()
    conn.close()
    print("Все данные из CSV файлов успешно импортированы в PostgreSQL!")

if __name__ == "__main__":
    upload_to_postgres()
