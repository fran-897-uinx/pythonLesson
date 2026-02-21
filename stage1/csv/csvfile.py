"""
CSV is used for logs, Report, User records and Data export
"""

import csv
# with open("data.csv", "w", newline="") as file:
#     """ Normal way to write to a csv file"""
#     writer = csv.writer(file)
#     writer.writerow(["Name", "Age", "Language"])
#     writer.writerow(["Mark",24, "Python"])
#     writer.writerow(["Franc",12, "C"])
    
    
# with open("data.csv", "r") as read:
#     reader = csv.reader(read)
#     for row in reader:
#         print(row)


contents = [
    {"name":"Mark", "age":32, "lang":"python", "skill":"web development"},
    {"name":"John", "age":23, "lang":"Ruby", "skill":"Devops"},
    {"name":"Frank", "age":40, "lang":".NET", "skill":"System automation"},
]

with open("pro.csv", "a", newline="") as file:
    """ This is the pro way of writing to a csv file """
    writer = csv.DictWriter(file, fieldnames=["name","age","lang","skill"])
    writer.writeheader()
    writer.writerows(contents)
    
with open("pro.csv", "r") as file:
    reader = csv.reader(file)
    for i in reader:
        print(i)




"""
NOTE:
PROJECT
1 use __name__==__"main"__
2 Accept a name from sys.argv
3 Generate a random ID
4 save the name + ID to a csv file 
5 print confirmation message
"""