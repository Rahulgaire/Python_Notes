import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",passwd="rahul@123")
if mycon.is_connected():
    print("Successfully Connected")
