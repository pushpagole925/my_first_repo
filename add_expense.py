import pymysql
conn = pymysql.connect(host="localhost", user="root", database="practice")
cur = conn.cursor()
cur.execute("INSERT INTO expenses(item,category, amount) VALUES (%s,%s,%s)",("Tea","Food",15))
conn.commit()
conn.close()
