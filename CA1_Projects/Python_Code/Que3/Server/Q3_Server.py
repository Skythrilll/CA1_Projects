import socket
import json
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["admission_db"]
collection = db["applicants"]

print("Connected to MongoDB successfully!")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen(5)

print("SERVER RUNNING... Waiting for client connection...")

while True:
    conn, addr = server.accept()
    print("Connected with:", addr)

    data = conn.recv(4096).decode()
    applicant = json.loads(data)

    result = collection.insert_one(applicant)

    registration_number = str(result.inserted_id)

    conn.send(registration_number.encode())

    conn.close()
