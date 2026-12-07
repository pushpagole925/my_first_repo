import pymysql

def connect():
    return pymysql.connect(host="localhost", user="root", database="practice")

def dekho():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT item, amount FROM expenses")
    for row in cur.fetchall():
        print(row[0], row[1])
    conn.close()

while True:
    print("1. Dekho")
    print("2. Exit")
    choice = input("Choice: ")
    if choice == "1":
        dekho()
    elif choice == "2":
        break
def total():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT SUM(amount) FROM expenses")
    result = cur.fetchone()
    print("Total:", result[0])
    conn.close()
while True:
    print("1. Dekho")
    print("2. Total")
    print("3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        dekho()
    elif choice == "2":
        total()
    elif choice == "3":
        break
def add():
    item = input("Item: ")
    category = input("Category: ")
    amount = int(input("Amount: "))
    conn = connect()
    cur = conn.cursor()
    cur.execute("INSERT INTO expenses(item, category, amount) VALUES (%s, %s, %s)", (item, category, amount))
    conn.commit()
    conn.close()
    print("Add ho gaya!")
while True:
    print("1. Dekho")
    print("2. Total")
    print("3. Add")
    print("4. Exit")
    choice = input("Choice: ")
    if choice == "1":
        dekho()
    elif choice == "2":
        total()
    elif choice == "3":
        add()
    elif choice == "4":
        break
