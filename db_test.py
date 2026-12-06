import pymysql
conn = pymysql.connect(host="localhost", user="root", database="practice")
cur = conn.cursor()
cur.execute("SELECT * FROM expenses")
for row in cur.fetchall():
    print(row)
conn.close()
