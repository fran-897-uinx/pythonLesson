import os  # always
from os import path

# #windows uses backslash and C:/ as root dir  / while linux uses forward slash and / #

# ptha1 = path.join("usr","bin","spam")  # i used path because i imported path directly from os (see in line 2)
# print(ptha1)  # with our print you will notice double backslash {its because one is escaping the other }

# # for i in Files:
# # ...     pathse = os.path.join("C:","users","desktop", i)
# # ...     print(pathse)
# # ...
# # output -----------------
# # C:users\desktop\file1.py
# # C:users\desktop\file2.py
# # C:users\desktop\file3.py


# # >>> for i in Files:
# # ...     pathse = os.path.join("C","users","desktop", i)
# # ...     print(pathse)
# # ...
# # output -------------------
# # C\users\desktop\file1.py
# # C\users\desktop\file2.py
# # C\users\desktop\file3.py

# print(os.getcwd()) # this is for current working dir
# print(os.chdir("C:\\Users\\DELL\\Desktop\\turotial\\automation")) # this is used to change the dir of any dir
# print(os.getcwd())

# # it throw out an error of FILENOTFOUNDERROR is the folder is not existing


#############-------------------------------------
# Absolute vs relative

# An absolute path, which always begins with the root folder  === C:\
# A relative path, which is relative to the program’s current working directory . == this dir and .. == parent_dir  ..\ or
# .\  used in linux (mostly)


############## --------------------=====
### Creating a new folder or dir  with python

# os.makedirs('C:\\Users\\DELL\\Desktop\\turotial\\file_eception\\automation\\mkdirpy')

############# ---------------


import shelve

# shelfile = shelve.open("testing")
# cates = [i for i in range(10)]
# shelfile["cates"] = cates
# shelfile.close()


# filename = "testing.txt"

# with open(filename, "w") as file:
#     cont = file.write("Hello world friends")


## creating a new file and adding people datas

# import json

# dictval = {}
# while True:
#     """list of questions"""
#     questions = ["first", "middle", "last"]
#     val = {}
#     for i in questions:
#         y = f"{i}name".title()
#         x = input(f"what is your {i} name dear \n")
#         val[y] = x

#     dictval = val
#     print(dictval)
#     ask = input("anyothe person? (yes/no)")
#     if "n" in ask:
#         break
#     # file = str(len("user") + 1) 
#     filename = f"user.json" 
#     try:
#         with open(filename, "x") as main:
#             json.dump(dictval, main)
#     except FileExistsError:
#         with open(filename, "a") as second:
#             json.dump(dictval, second)
#     except FileNotFoundError:
#         print("no Sure file please create one")
        
### --------------- organzing files --------------

## using shutil module 
import shutil