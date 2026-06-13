import sqlite3
from cryptography.fernet import Fernet
import secrets
import string
import os


DB_FILE ="password_manager.db"
kEY_FILE="encryption.key"


# Load or generate encryption key
def load_key():
    if not os.path.exists(kEY_FILE):
        with open(kEY_FILE, 'wb') as key_file:
            key_file.write(Fernet.generate_key())
    with open(kEY_FILE, 'rb') as key_file:
        return key_file.read()


# Encrypt and Decrypt functions

def encrypt(text,cipher):
    return cipher.encrypt(text.encode()).decode()

def decrypt(text,cipher):
    return cipher.decrypt(text.encode()).decode()

#Generate random password

def generate_password(length=10):
    return "".join(secrets.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(length))

#Initialize database

def init_db():
    with sqlite3.connect(DB_FILE) as conn:
       conn.execute('''CREATE TABLE IF NOT EXISTS password(
                    id INTEGER PRIMARY KEY ,
                    service TEXT,
                    username TEXT,
                    password TEXT)'''  )

#Add password to database


def add_password(service,username,password,cipher):
    encrypted_password=encrypt(password,cipher)
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("INSERT INTO password(service,username,password) VALUES (?,?,?)",
                    (service,username,encrypted_password))
        
# Retrieve password from database

def retrieve_password(service,cipher):
    with sqlite3.connect(DB_FILE) as conn:
        rows=conn.execute("SELECT username,password FROM password WHERE service=?",(service,)).fetchall() 
    return[(row[0],decrypt(row[1],cipher)) for row in rows] if rows else [  ]

# Main Program

def main():
    cipher=Fernet(load_key())
    init_db()

    while True:
        print("1. Add Password")
        print("2. Retrieve Password")
        print("3. Generate Random Password")
        print("4. Exit")
        choice=input("Enter your choice: ")
    
        if choice=="1":
            service=input("Enter service name: ")
            username=input("Enter username: ")
            password=input("Enter password: ")
            add_password(service,username,password,cipher)
            print("Password added successfully!")
        
        elif choice=="2":
            service=input("Enter service name: ")
            results=retrieve_password(service,cipher)
            if results:
                for username,password in results:
                    print(f"Username: {username}, Password: {password}")
            else:
                print("No credentials found for this service.")
        elif choice=="3":
            length=int(input("Enter desired password length: "))
            print("Generated Password:",generate_password(length))
        elif choice=="4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__=="__main__":
    main()