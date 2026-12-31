import pymysql
from config import DB_CONFIG


class DatabaseClinet:
    def __init__(self):
        self.config = DB_CONFIG

    def execute(self, sql):
        conn = pymysql.connect(**self.config)
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql)
                result = cursor.fetchall()
                return result
        finally:
            conn.close()

    def valibase(self) -> bool:
        """验证当前数据库是否正常"""
        try:
            conn = pymysql.connect(**self.config)
            conn.close()
            return True
        except:
            return False

if __name__ == "__main__":
    db = DatabaseClinet()
    print("当前数据库连接状态", db.valibase())
    result = db.execute("select * from sales_orders where region = '南美' ")
    print(result)