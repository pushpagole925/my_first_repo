import pymysql
conn = pymysql.connect(host="localhost", user="root", database="practice")
cur = conn.cursor()
item = input("Tea:")
category = input("Food:")
amount = int(input("15:"))
cur.execute("INSERT INTO expenses(item,category, amount) VALUES (%s,%s,%s)",("Tea","Food",15))
conn.commit()
conn.close()
