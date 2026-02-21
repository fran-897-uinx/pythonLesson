# Detect OS

# Run:

# python --version :good

# ipconfig or ifconfig :good

# Capture output :good

# Print success or failure :good

# Log output to a file

import platform, subprocess,os,sys

def createfile():
    if not os.path.exists("output.txt"):
        with open("output.txt","x") as done:
            done.writelines("This the output of the truth")

def version():
    cmd = subprocess.run(["python", "--version"], capture_output=True,text=True)
    if cmd.returncode != 0:
        print("Progam failed")
        print(cmd.stderr)
        with open("output.txt","a") as file:
            file.writelines(str(cmd.stderr))
    else:
        print(cmd.stdout)
    with open("output.txt","a") as file:
        file.writelines(str(cmd.stdout))


def netconfig():
    if platform.system().lower() == "windows":
        output = ["ipconfig"]
    else:
        output = ["ifconfig"]

    result = subprocess.run(output, capture_output=True, shell=True, text=True)
    check = result.returncode
    erro = result.stderr
    lines = result.stdout.splitlines()
    if check != 0:
        print("command error")
        print(erro)
        with open("output.txt","a") as file:
            file.writelines(str(erro))
    else:
        for line in lines:
            print(line)
            with open("output.txt","a") as file:
                file.writelines(str(line))

def main():
    createfile()
    if len(sys.argv) == 1:
        version(), netconfig()
        return

if __name__ == "__main__":
    main()
    
    
    
    
# import platform
# import subprocess
# import sys
# from pathlib import Path

# LOG_FILE = Path("output.txt")

# def init_log():
#     if not LOG_FILE.exists():
#         LOG_FILE.write_text("=== Automation Output Log ===\n")

# def run_python_version():
#     result = subprocess.run(
#         ["python", "--version"],
#         capture_output=True,
#         text=True
#     )

#     with LOG_FILE.open("a") as log:
#         if result.returncode != 0:
#             print("Python version check failed")
#             print(result.stderr)
#             log.write(result.stderr + "\n")
#         else:
#             print(result.stdout)
#             log.write(result.stdout + "\n")

# def run_network_config():
#     cmd = ["ipconfig"] if platform.system() == "Windows" else ["ifconfig"]

#     result = subprocess.run(cmd, capture_output=True, text=True)

#     with LOG_FILE.open("a") as log:
#         if result.returncode != 0:
#             print("Network command failed")
#             print(result.stderr)
#             log.write(result.stderr + "\n")
#         else:
#             for line in result.stdout.splitlines():
#                 print(line)
#                 log.write(line + "\n")

# def main():
#     init_log()
#     if len(sys.argv) == 1:
#         run_python_version()
#         run_network_config()

# if __name__ == "__main__":
#     main()
