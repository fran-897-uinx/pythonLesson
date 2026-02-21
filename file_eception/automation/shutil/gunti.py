import os
import shutil,zipfile

### adding a file to a folder 
current = os.getcwd()
previous = "C:\\Users\\DELL\\Desktop\\turotial\\file_eception\\automation"
file = os.path.join(previous, "file_ext.py")
# shutil.copy(file, current)

### coping file content to file 
file2 = os.path.join(current, "epriment.txt")

# shutil.copy(file, file2)

# test=shutil.disk_usage(file)
# print(test)
# terminal = shutil.get_terminal_size()
# print(terminal)
# forma = shutil.get_unpack_formats()
# print(forma)
# huchdir =os.path.join(current, "hush", "hush2","yuy83","teabanicle")
# if os.path.exists(huchdir) == True:
#     print("file created", huchdir)
# else:
#     print(False)
# archive = shutil.get_archive_formats()
# print("achrive formats \n")
# print(archive)
# try:
#     os.makedirs(os.path.join(current, "hush", "hush2","yuy83","teabanicle"))

huchdir =os.path.join(current, "hush", "hush2","yuy83","teabanicle")
#     check = os.path.join(huchdir, "tes.txt")
#     with open(check, "x") as texting:
#         texting.write("hello friend wellcome to the end of your day ")
#     shutil.make_archive("archive", "bztar", previous, current)
# except FileNotFoundError:
#     print("file not found")
# except FileExistsError:
#     print("sorry dear file already exists")
# try:
#     os.rmdir(huchdir)
# except OSError:
#     shutil.rmtree(huchdir)

#     if os.path.exists(huchdir) == False:
#         print("folder deleted")
#     else:
#         print("the folder is still avalable")

# try:
#     os.makedirs(huchdir)
#     if os.path.exists(huchdir):
#         print("File created👍")
#     shutil.rmtree(huchdir)
#     if os.path.exists(huchdir) == False:
#         print("file deleted sucessfully ")
# except FileExistsError:
#     print("sorry file already is delete it from here")
#     try:
#         shutil.rmtree(huchdir)
#         if os.path.exists(huchdir) == False:
#             print("file deleted sucessfully ")
#     except FileNotFoundError:
#         print("sorry file is not found")

# for i in os.listdir():
#     if i.endswith(".py"):
#         print(i)

print(shutil.get_archive_formats())

shutil.make_archive(file2,"zip",)
print(current)

os.chdir(previous)
examzip = zipfile.ZipFile("shutil.zip")
print(f"""name of files in the zipfile: \n{examzip.namelist()} , {examzip.getinfo("hush/hush2/tar.py")}""")
