# # while True:
# #      import time
# #      ingregents = [];
# #      print("Good afternoon please what are the required ingredent");
# #      provided = input("please provide the required ingredients  when done just type done ", ).lower();
# #      if provided == "done":
# #          continue;
# #      else:
# #          if provided != "done":
# #              ingregents.insert(0, provided);
# #          else:
# #              print(len(ingregents));
# #              continue;

# #      print("please call the best chef")
# #      time.sleep(20)
# #      print("the chef is here ",)
# #      chef =[]
# #      chef_igredgrnts = input("chef please what are your reqired ingregents")
# #      for i in ingregents:
# #          if chef == i:
# #              print(F"we have {i}")
# #          else:
# #              for x in chef:
# #                  ingregents.append(x)
# #                  print(f"we just added {x} now ")
        
        
        
        
        
        
        
# # import time
# # password = input("Enter your password ",).lower()
# # start = time.time()
# # char = "abcdefghijklmnopqrstuvwxyz"
# # guess = []
# # for val in range(5):
# #     a = [i for i in char]
# #     for y in range(val):
# #           a = [x + i for i in char for x in a ]
# #     guess = guess + a
# #     if password == guess:
# #          break
# # end = time.time()
# # clock = (f"startTime: {start} \n endTime: {end}")
# # tiktok = str(start - end)
# # print(f"your password: {guess}")
# # print(f"it took {tiktok}")
# # print(f"time details {clock}")

# # while True:
# # ...     password = input("Enter your password ",).lower()
# # ...     start = time.time()
# # ...     char = "abcdefghijklmnopqrstuvwxyz"
# # ...     guess = []
# # ...     for val in range(5):
# # ...         a = [i for i in char]
# # ...         for y in range(val):
# # ...             a = [x + i for i in char for x in a ]
# # ...         guess = guess + a
# # ...         if password == guess:
# # ...             break
# # ...     end = time.time()
# # ...     clock = (f"startTime: {start} \n endTime: {end}")
# # ...     tiktok = str(start - end)
# # ...     print(f"your password: {guess}")
# # ...     print(f"it took {tiktok}")
# # ...     print(f"time details {clock}")


# #  new testing 

# users = {}
# while True:
#          import pprint
#          name = input("what is your nickname ",)
#          details = ["firstname", "lastname", "lang", "skills"]
#          c = {}

#          for i in details:
#                  value = input(f"what is your {i} ")
#                  c[i] = value

#          users[name] = c
#          print(f"{name} saved ",)

#          again = input("add another user (yes/no) \n ").lower()
#          if "no" in again:
#                  break;
# print("Users below ") 
# pprint.pprint(users)


# def nick_name(length):
#     import time
#     import random  # you wanted random

#     print("Your name must be more than 7 characters total.\n")

#     first = input("What is your firstname? ")
#     last = input(f"Hello {first}, what is your lastname? ")
#     surname = input(f"Hey {first}, would you like to add your surname? (optional) ")

#     print(f"We will make your nickname {length} characters long.")
#     print("Generating nickname, please wait...\n")

#     time.sleep(2)  # shorter wait for testing

#     # Create a base nickname
#     if surname.strip() == "":
#         # no surname
#         nickname = first[:3] + last[:3]
#     else:
#         # using random from surname
#         char = random.choice(surname)  # pick one random letter from surname
#         nickname = first[:3] + char + last[:3]

#     # adjust to required length
#     length = int(length)
#     if len(nickname) < length:
#         # add random letters if too short
#         extra = ''.join(random.choice("abcdefghijklmnopqrstuvwxyz") for i in range(length - len(nickname)))
#         nickname += extra

#     return nickname[:length].upper()


# def fruits(fruit_list, num_list):
#     """Pair each fruit with a number by index and print result."""
    
#     length = min(len(fruit_list), len(num_list))

#     for i in range(length):
#         print(f"{fruit_list[i]}-{num_list[i]}")



# import time
# import itertools

# def crack_password(password):
#     chars = "abcdefghijklmnopqrstuvwxyz"
#     start = time.time()

#     for length in range(1, 6):  # passwords of length 1 to 5
#         for guess in itertools.product(chars, repeat=length):
#             guess = "".join(guess)
#             if guess == password:
#                 end = time.time()
#                 return guess, end - start

#     return None, None







# >>> def Ngn(number):
# ...     if number.isdecimal():
# ...         num = str(number)
# ...         num1 = list(num)
# ...     num1 = list(number)
# ...     if num1[0] == '0':
# ...         num1[0] = '+234'
# ...     else:
# ...         num1.insert(0, '+234')
# ...     num1.insert(4, '-')
# ...     num1.insert(8, '-')
# ...     print("below is your formated number ")
# ...     print(num1)
# ...     print("below is the length ")
# ...     print(len(num1))
# ...
# >>>


# message = "my phone numbers are +234-704-311-8841 and  +234-904-590-5596"

# for i in range(len(message)):
#     check = message[i:i+17]
#     if Nigeria_phone(check):
#         print(f"Phone Numbers Here are {check}")   




# def email(*email):
# ...     token = str(email)
# ...     import re
# ...     match = re.compile(r'[a-zA-Z0-9]+@+[gmail|email|yahoo]+.com')
# ...     test = match.findall(token)
# ...     if test == None:
# ...         return False;
# ...     else:
# ...         print(f"we found {len(test)} emails \n see them below")
# ...         return test;
# ...

