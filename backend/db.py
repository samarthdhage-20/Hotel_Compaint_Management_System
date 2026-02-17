import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Samarth@12345",
    database="hotel_qms"
)

cursor = db.cursor(dictionary=True)
