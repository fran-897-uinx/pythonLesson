"""THIS FILE IS TO CREATE SNORT AMV (SNORT -- AUTOMATED VERSION)"""

import os

### this line will get the dir where the folder will be created ####

userDir = os.getlogin()  ## this get the logged in user
creationDir = f"C:\\Users\\{userDir}\\Desktop"  ## this go to user desktop

## creating the group folder where the other folder will be
folder = os.path.join(creationDir, "SnortAMV")
os.mkdir(folder)

## moving into the dir

os.chdir(folder)
## checking

if os.getcwd() == folder:
    with open("main.py", "x") as mainfile:
        content = mainfile.write("## Entry point of the project")

    with open("setup.py", "x") as setupfile:
        cont = setupfile.write("## Scripts for initial setup and installation")
    os.makedirs("modules")
    nextd = os.path.join(folder, "modules")
    os.chdir(nextd)
    if os.getcwd() == nextd:
        open("__init__.py", "x")
        os.mkdir("acc_managt")
        os.mkdir("configuration")
        os.mkdir("utilities")
        os.chdir(os.path.join(nextd, "acc_managt"))
        files = ["__init__.py", "creat_acc.py", "delete_acc.py", "update_acc.py"]
        for i in files:
            open(i, "x")
        os.chdir(os.path.join(nextd, "configuration"))
        conffiles = [
            "__init__.py",
            "setup_rules.py",
            "modify_conf.py",
            "validate_conf.py",
        ]
        for x in conffiles:
            open(x, "x")
        os.chdir(os.path.join(nextd, "utilities"))
        utifiles = ["__init__.py", "check_depend.py", "error_hander.py"]
        for u in utifiles:
            open(u, "x")

print("Done Building ")
