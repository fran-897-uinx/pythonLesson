import random 
import string
import hashlib

print(random.randint(1,19))
print(random.randrange(1,19))
print(random.randbytes(6))
print(random.choice(range(1,10)))

##### password generator 
text = string.ascii_letters + string.digits + string.punctuation
password = "".join(random.choice(text) for x in range(16))
hashied = hashlib.sha256(password.encode("utf-8")).hexdigest()
print("Password:", password.strip())
print("Hashed password", hashied.strip() )
print(len(password))


"""
New coloring text tip or trick 
>>> print("\033[32m Hello world")
 Hello world
>>> print("\033[35m Hello world")
 Hello world
>>> print("\033[33m Hello world")
 Hello world
>>>

those output above are test color design
just use \033[any number and m at the end of the number from 1 - 9 style the text

but \033[3* i.e any num in range of 30 will give the text color
and \033[4* i.e any num in range of 40 will give the text background color 
"""