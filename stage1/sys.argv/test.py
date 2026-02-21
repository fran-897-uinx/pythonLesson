import sys


# print(sys.argv)

# # output
# # python test.py hello friend
# # ['test.py', 'hello', 'friend']

"""
NOTE:
sys.argv[0] == file name
sys.argv[1] == first argument
sys.argv[2] == second argument 
............
"""


#### Real Command Tool
def greating():
    """This function accepts the user name
    with file eg: test.py Markelson"""
    try:
        detail = sys.argv[1]

        if len(sys.argv) < 1:
            print("Please put your name")

        if detail:
            print(f"welcome {detail}")
        else:
            print("Add you name please")
    except IndexError:
        print(
            """please put in your name
              example test.py Markelson
              """
        )


greating()
