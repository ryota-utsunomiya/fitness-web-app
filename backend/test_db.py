from sqlalchemy import text

from database import engine


try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("DB接続成功！")
        print(result.scalar())

except Exception as e:
    print("DB接続失敗")
    print(e)