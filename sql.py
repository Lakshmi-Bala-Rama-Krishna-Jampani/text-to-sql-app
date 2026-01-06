import sqlite3

##connect to the database
connection = sqlite3.connect('student.db')

##create a cursor object to insert record, create table and retrieve data
cursor = connection.cursor()

##create a table
table_info="""
Create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT);
"""

cursor.execute(table_info)


##insert some records into the table
cursor.execute("INSERT INTO STUDENT(NAME, CLASS, SECTION, MARKS) VALUES('John', '10', 'A', 90)")
cursor.execute("INSERT INTO STUDENT(NAME, CLASS, SECTION, MARKS) VALUES('Jane', '10', 'B', 85)")
cursor.execute("INSERT INTO STUDENT(NAME, CLASS, SECTION, MARKS) VALUES('Jim', '10', 'C', 80)")
cursor.execute("INSERT INTO STUDENT(NAME, CLASS, SECTION, MARKS) VALUES('Jill', '10', 'D', 75)")
cursor.execute("INSERT INTO STUDENT(NAME, CLASS, SECTION, MARKS) VALUES('Jack', '10', 'E', 70)")

##Display the records in the table
print("The inserted records are:")

data = cursor.execute("SELECT * FROM STUDENT")

for row in data:
    print(row)

##close the connection
connection.commit()
connection.close()