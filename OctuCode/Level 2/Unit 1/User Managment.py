import os
import time

def clear_screen():
  os.system("cls") if os.name == "nt" else os.system("clear")
  
  
  
class User:
  def __init__(self, first, last, email, password, status="inactive"):
    self.first = first
    self.last = last
    self.email = email
    self.password = password
    self.status = status
    
  def display(self):
      print(f"First Name: {self.first}")
      print(f"Last Name: {self.last}")
      print(f"Email: {self.email}")
      print(f"Password: {self.password}")
      print(f"Status: {self.status}")
      

      
def user():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    email = input("Enter E-mail: ")
    password = input("Enter password: ")
    print("User added successfully\n")
    time.sleep(2)
    
    return User(first_name, last_name, email, password)
    

users = []

while True:
  
  print("Welcome to User Managment\n")
  print("""Choose an Action:
1. Add new user
2. Display all users
3. Exit\n""")
  
  choice = input("Enter your choice: ")
  
  if choice == "1":
    new_user = user()
    users.append(new_user)
    continue
  
  elif choice == "2":
    clear_screen()
    print("Displaying all users...\n")
    time.sleep(1.5)
    
    if not users:
      print("No users found.")
    else:
      for u in users:         # <-- Loops through EVERY user in your list
        u.display()           # <-- Prints each one
        print("________________")
  
  elif choice == "3":
    print("Exiting...")
    break
  
  else:
    print("Invalid Choice! Try again")
    time.sleep(1)
    clear_screen()
    continue