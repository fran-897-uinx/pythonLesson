# """
# NOTE:
# PROJECT
# 1 use __name__==__"main"__ /
# 2 Accept a name from sys.argv /
# 3 Generate a random ID /
# 4 save the name + ID to a csv file
# 5 print confirmation message
# """

# import sys
# import random
# import csv
# import string
# import hashlib


# def print_help():
#     print(
#         """
#     \033[32m\033[3m Welcome To my Stage 1 Python project
#     \033[0m
#     python assignment.py adduser   will ask for your details
#     python assignment.py details   will show you your details 
#     python assignment.py user   will ask  for your username
#     python assignment.py pass   will assk for your password 
#     --------------------------------------------------------
#     NOTE: if all this field not filled your will not be valid  
#      """
#     )


# users = {}

# file = "project.csv"


# def final():
#     print_help()
#     inside = {}
#     try:
#         cmd = sys.argv[1]
#         if len(sys.argv) > 2:
#             print(
#                 """
#              \033[31m Please Dear enter any of the value below
#              \033[0m
#              python assignment.py adduser   will ask for your details  
#              python assignment.py details   will show you your details
#              python assignment.py user   will ask  for your username
#              python assignment.py pass   will assk for your password 
#             """
#             )

#         if cmd == "adduser":
#             username = input("Please what Username will you like to use ")
#             name = input("Hello dear what is your name ")
#             lang = input("Hello dear what language do you speak ")
#             password = input(
#                 "Please do well to write down this password to remember it "
#             )
#             password = hashlib.sha256(password.encode("utf-8")).hexdigest()
#             while len(username) <= 0:
#                 username = input("Please what Username will you like to use ")
#             if len(name) and len(lang) and len(password) and len(username) > 0:
#                 inside["name"] = name
#                 inside["language"] = lang
#                 inside["password"] = password
#                 users[username] = inside

#         text = string.ascii_letters + string.digits
#         mix = "".join(random.choice(text) for i in range(6))
#         Id = f"u-{mix}"
#         inside["id"] = Id
#         output = [inside]

#         with open(file, "a", newline="") as result:
#             writer = csv.DictWriter(
#                 result, fieldnames=["id", "name", "language", "password"]
#             )
#             writer.writeheader()
#             writer.writerows(output)

#         with open(file, "r") as read:
#             reader = csv.reader(read)
#             for i in reader:
#                 print(i)

#     ###----------------------------THE END LINE CODE--------------------------------------#######
#     except IndexError:
#         print(
#             """
#     \033[31m Please Dear enter any of the value below
#     \033[0m
#     python assignment.py adduser   will ask for your Details 
#     python assignment.py lang   will ask for your language 
#     python assignment.py user   will ask  for your username
#     python assignment.py pass   will assk for your password 
#     """
#         )


# if __name__ == "__main__":
#     final()



# ############# IMPROVED VERSION ######################
# import sys
# import random
# import csv
# import string
# import hashlib
# import os

# FILE = "project.csv"


# def print_help():
#     print(
#         """
#     \033[7m \033[35m Welcome To my Stage 1 Python project \033[0m

#     python assignment.py adduser    -> register a new user
#     python assignment.py details    -> show all user records
#     python assignment.py user       -> ask for username
#     python assignment.py pass       -> ask for password 

#     NOTE: All fields must be filled for the user to be valid  
#     """
#     )


# def ensure_csv():
#     """Create the CSV only once with header."""
#     if not os.path.exists(FILE):
#         with open(FILE, "w", newline="") as f:
#             writer = csv.DictWriter(
#                 f, fieldnames=["id", "name", "language", "password"]
#             )
#             writer.writeheader()


# def generate_id():
#     text = string.ascii_letters + string.digits
#     mix = "".join(random.choice(text) for _ in range(6))
#     return f"u-{mix}"


# def add_user():
#     username = input("Username: ").strip()
#     name = input("Name: ").strip()
#     lang = input("Language: ").strip()

#     password = input("Password (will be hashed): ").strip()
#     hashed = hashlib.sha256(password.encode()).hexdigest()

#     if not (username and name and lang and password):
#         print("All fields are required. User not created.")
#         return

#     record = {
#         "id": generate_id(),
#         "name": name,
#         "language": lang,
#         "password": hashed,
#     }

#     with open(FILE, "a", newline="") as f:
#         writer = csv.DictWriter(
#             f, fieldnames=["id", "name", "language", "password"]
#         )
#         writer.writerow(record)

#     print("User created successfully.")


# def show_details():
#     with open(FILE, "r") as f:
#         reader = csv.reader(f)
#         for row in reader:
#             print(row)


# def main():
#     ensure_csv()

#     if len(sys.argv) == 1:
#         print_help()
#         return

#     cmd = sys.argv[1]

#     if cmd == "adduser":
#         add_user()
#     elif cmd == "details":
#         show_details()
#     else:
#         print_help()


# if __name__ == "__main__":
#     main()
