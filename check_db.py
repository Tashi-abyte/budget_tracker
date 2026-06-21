from db_config import engine

try:
    with engine.connect() as connection:
        print("Success! The database is connected.")
except Exception as e:
    print(f"Connection failed. Error: {e}")