# 2.1 enum: Enumeration Type
# The enum module defines an enumeration type with iteration and comparison capabilities.
# It can be used to create well-defined symbols for values, instead of using literal integers or
# strings.

# 2.1.1 Creating Enumerations
# import enum

# class Exam_result(enum.Enum):
#     Bioligy = 91
#     Chemistry = 67
#     Maths = 88
#     Physic = 80

# print('Subject Name: {} score: {}'.format(Exam_result.Bioligy.name,Exam_result.Bioligy.value,))

## 2.1.2 Iteration

# for exam in Exam_result:
#     print('{:10} score:{}%'.format(exam.name,exam.value))

### read morre about enum

#### -------- 2.2 Collections
# The collections module includes container data types beyond the built-in types list, dict, and tuple

##### ---2.2.1 ChainMap: Search Multiple Dictionaries
# The ChainMap class manages a sequence of dictionaries, and searches through them in the
# order they appear to find values associated with keys. A ChainMap makes a good “context”
# container, since it can be treated as a stack for which changes happen as the stack grows,
# with these changes being discarded again as the stack shrinks


## 2.2.1.1 Accessing Value
# import collections

# item1 = {'a': 2, 'b': 5, 'c': 10, 'd': 9, 'e': 12, 'f': 32}
# item2 = {'y': 5, 't': 22, 'h': 34, 'c': 4, 'j': 54, 'm': 52}

# C = collections.ChainMap(item1,item2)

# print('keys = {} value = {} sum of value is ={}'.format(list(C.keys()),list(C.values()),sum(list(C.values()))))
# print("Mapping \n",C.maps)

# 2.2.2 Counter: Count Hashable Objects 
# A Counter is a container that keeps track of how many times equivalent values are added.
# It can be used to implement the same algorithms for which other languages commonly use
# bag or multiset data structures.

## 2.2.2.1 Initializing 

# import collections

# # print(collections.Counter(['a', 'b', 'c', 'a', 'b', 'b']))
# # print(collections.Counter({'a': 2, 'b': 3, 'c': 1}))
# # print(collections.Counter(a=2, b=3, c=1))


# ### Adding to an empty counter
# c = collections.Counter()
# print(c)
# c.update("dsjkhnabdhhhdhhhabsvdjkau")
# print(c)
# c.update(["small","big","small","large","big"])
# print(c.total())

sen = "Well this is the Main Problem. and This friend of my is so mad"
## Accessing Counts
import collections
c = collections.Counter(sen)

for words in c:
    print('{} : {}'.format(words, c[words]))