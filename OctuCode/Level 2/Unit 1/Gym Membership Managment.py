import os
import time


def clear_screen():
  os.system("cls") if os.name == "nt" else os.system("clear")


class User:

  def __init__(self, first, last, ID, status):
    self.first = first
    self.last = last
    self.ID = ID
    self.status = status

  def display(self):
    print(f"First Name: {self.first}")
    print(f"Last Name: {self.last}")
    print(f"Id: {self.ID}")
    print(f"Status: {self.status}")


def user():
  clear_screen()
  first_name = input("Enter first name: ")
  last_name = input("Enter last name: ")
  ID = input("Enter membership ID: ")
  status = input("Enter membership status (active), or click enter (inactive): ")
  if status == "":
    status = "inactive"
  else:
    status = "active"
  print("\nMember added successfully")
  time.sleep(2)

  clear_screen()

  return User(first_name, last_name, ID, status)


members = []

while True:
  print("Welcome to Gym Membership Management\n")
  print("""Choose an Action:
1. Add new member
2. Display all members
3. Search for a member
4. Exit\n""")

  choice = input("Enter your choice: ")

  if choice == "1":
    new_user = user()
    members.append(new_user)
    continue

  elif choice == "2":
    clear_screen()
    print("Displaying all users...\n")
    time.sleep(1.5)

    if not members:
      print("No users found.")
    else:
      for u in members:
        u.display()
        print("________________")
    time.sleep(5)
    clear_screen()
    continue

  elif choice == "3":
    clear_screen()
    if not members:
      print("No members to search.")
      time.sleep(2)
      clear_screen()
      continue

    print("""Search by:
1. First Name
2. Membership ID
3. Membership Status\n""")
    search_choice = input("Enter your choice: ")

    found = False

    if search_choice == "1":
      search_name = input("Enter first name to search: ").lower()
      clear_screen()
      for u in members:
        if u.first.lower() == search_name:
          u.display()
          print("________________")
          found = True

    elif search_choice == "2":
      search_id = input("Enter membership ID to search: ")
      clear_screen()
      for u in members:
        if u.ID == search_id:
          u.display()
          print("________________")
          found = True

    elif search_choice == "3":
      search_status = input("Enter status (active/inactive): ").lower()
      clear_screen()
      for u in members:
        if u.status.lower() == search_status:
          u.display()
          print("________________")
          found = True

    else:
      print("Invalid search choice!")
      time.sleep(1.5)
      clear_screen()
      continue

    if found == False:
      print("No matching member found.")

    time.sleep(4)
    clear_screen()
    continue

  elif choice == "4":
    print("Exiting...")
    break

  else:
    print("Invalid Choice! Try again")
    time.sleep(1)
    clear_screen()
    continue