import mysql.connector

con = mysql.connector.connect(host="localhost",user="root",password="1234",database="bookstore")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS books(book_id INT PRIMARY KEY,title VARCHAR(150),author VARCHAR(100),category VARCHAR(50),price DECIMAL(10,2),stock INT)""")
con.commit()


def insert_book():
    id = int(input("Enter Book ID:"))
    title = input("Enter Title:")
    author = input("Enter Author:")
    category = input("Enter Category:")
    price = float(input("Enter Price:"))
    stock = int(input("Enter Stock"))

    cur.execute("INSERT INTO books VALUES(%s,%s,%s,%s,%s,%s)",(id, title, author, category, price, stock))
    con.commit()
    print("Book inserted successfully")


def display_books():
    cur.execute("SELECT * FROM books")
    for row in cur.fetchall():
        print(row)


def search_book():
    id=int(input("Enter Book ID: "))
    cur.execute("SELECT * FROM books WHERE book_id=%s", (id,))
    row=cur.fetchone()

    if row:
        print(row)
    else:
        print("Book not found")


def update_price():
    id=int(input("Enter Book ID: "))

    price=float(input("Enter New Price: "))

    cur.execute("UPDATE books SET price=%s WHERE book_id=%s",(price, id))
    
    con.commit()
    
    print("Records updated:", cur.rowcount)


def delete_book():
    id=int(input("Enter Book ID: "))

    cur.execute("DELETE FROM books WHERE book_id=%s", (id,))
    
    con.commit()

    if cur.rowcount > 0:
        print("Book deleted successfully")
    else:
        print("Book not found")


def low_price():
    
    cur.execute("SELECT * FROM books WHERE price < 500")

    for row in cur.fetchall():
        print(row)


def category_count():
    
    cur.execute("""SELECT category, COUNT(*)FROM booksGROUP BY category""")

    for row in cur.fetchall():
        print(row)


def second_highest_price():
    
    cur.execute("""SELECT DISTINCT price FROM booksORDER BY price DESC LIMIT 1 OFFSET 1""")

    row=cur.fetchone()

    if row:
        print("Second highest price:", row[0])
    else:
        print("Second highest price does not exist")


while True:
    
    print("ONLINE BOOK MANAGEMENT")
    print("1.Insert Book")
    print("2.Display Books")
    print("3.Search Book")
    print("4.Update Price")
    print("5.Delete Book")
    print("6.Books Below 500")
    print("7.Category Count")
    print("8.Second Highest Price")
    print("9.Exit")

    try:
        choice=int(input("Enter your choice: "))
        if choice==1:
            insert_book()
        elif choice==2:
            display_books()
        elif choice==3:
            search_book()
        elif choice==4:
            update_price()
        elif choice==5:
            delete_book()
        elif choice==6:
            low_price()
        elif choice==7:
            category_count()
        elif choice==8:
            second_highest_price()
        elif choice==9:
            break
        else:
            print("Invalid choice")

    except mysql.connector.Error as e:
        print("Database Error:",e)
        con.rollback()

    except ValueError:
        print("Enter valid input")

cur.close()
con.close()