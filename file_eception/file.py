# with open(file="fiel.txt") as testfile:
#     content = testfile.read()
# print(content)

# # print the file by line
# with open(file="fiel.txt") as testfile:
#     for i in testfile:
#         print(i.strip())
    

# marking a list of i from the file 


# with open(file="fiel.txt") as testfile:
#     files = testfile.readlines()

  
# print("write any bash symbol or symbol")
# puzi = input("write any word of your choose " )
# if puzi in files:
#     print("congrat")
# else:
#     print("try again dear")
    
# print(files)
    
# llondu = []
# for file in files:
#     llondu.append(file.strip())
 

# filename = "empty.txt"

# # with open(filename, "w") as nodeObject:
# #     nodeObject.writelines(f"This was writen from file.py {filename} arj=01;31:*.taz=01;31:*.lha=01;31:*.lz4=01;31:*.lzh=01;31:*.lzma=01;31:")

# with open(filename, "r+") as Nobject:
#    content = Nobject.readlines()
#    Nobject.write(f"This was writen from file.py {filename} arj=01;31:*.taz=01;31:* \n.lha=01;31:*.lz4=01;31:*.lzh=01;31:*.lzma=01;31: wsgjygsd,gbsmhjgfhtvnsdhchhgsdhgsd\n")
#    Nobject.write(f"This was writen from file.py {filename} ar")
# print(content)






# numbers = [i for i in range(2, 15, 2)]
# def createUsers(file):
#     import json
#     users = {}
#     while True:
#             import pprint
#             name = input("what is your nickname ",)
#             details = ["firstname", "lastname", "lang", "skills"]
#             c = {}

#             for i in details:
#                     value = input(f"what is your {i} ")
#                     c[i] = value

#             users[name] = c
#             print(f"{name} saved ",)

#             again = input("add another user (yes/no) \n ").lower()
#             if "no" in again:
#                     break;
#     print(" See your Users below ") 
#     pprint.pprint(users)
#     try:
#         with open(file, "a") as test:
#             json.dump(users, test)
            
#         with open(file) as test:
#             result = json.load(test)
#             print("this print means that your details as been stored in your file")
#             print(result)
#     except FileNotFoundError:
#         print("please make sure the file exits Thanks")



# hushdetails = createUsers("json.json")
# benital = createUsers("user.json")


# from Admin import user

# print(user.json)
# with open("user.json", "r") as userD:
#     cont = userD.read()


import shelve 

shelvefiel