# Move from running commands → controlling live system processes.

# This is where Python becomes a system controller, not just a runner.



# 12.1 What “Process Management” Means

# A process is:

# A running program (Python, Snort, browser, service, daemon)

# Process management includes:

# Listing processes

# Identifying a target process

# Monitoring resource usage

# Stopping or restarting processes safely

# This skill is mandatory for:

# Automation agents

# Watchdogs

# Security tooling

# Snort companions
######## Why psutil Is Mandatory ###########

# The standard library cannot do this reliably.

# psutil gives you:

# Process IDs (PID)

# CPU / memory per process

# Status (running, sleeping, zombie)

# Kill / terminate controls

# This is industry standard.

""" this prints out all process """
#  for proc in psutil.process_iter(["pid","name","username","status","cpu_percent"]):
# ...     print(proc.info)

# for proc in psutil.process_iter(["pid","name","username","status","cpu_percent"]):
# ...     if proc.info["status"] != "running":
# ...         print(proc.info)


#  def running_process(name):
# ...     for proc in psutil.process_iter(["name","connections","cwd"]):
# ...         if name.lower() in proc.info["name"].lower():
# ...             print(proc.info)
# ...             return True
# ...     return False
# ...
# >>>
# >>> print(running_process("python"))
# Traceback (most recent call last):
#   File "<python-input-65>", line 1, in <module>
#     print(running_process("python"))
#           ~~~~~~~~~~~~~~~^^^^^^^^^^
#   File "<python-input-63>", line 2, in running_process
#     for proc in psutil.process_iter(["name","connections","cwd"]):
#                 ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#   File "C:\Users\DELL\AppData\Local\Programs\Python\Python313\Lib\site-packages\psutil\__init__.py", line 1542, in process_iter
#     proc.info = proc.as_dict(attrs=attrs, ad_value=ad_value)
#                 ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#   File "C:\Users\DELL\AppData\Local\Programs\Python\Python313\Lib\site-packages\psutil\__init__.py", line 567, in as_dict
#     raise ValueError(msg)
# ValueError: invalid attr name 'connections'
# >>> def running_process(name):
# ...     for proc in psutil.process_iter(["name","cwd"]):
# ...         if name.lower() in proc.info["name"].lower():
# ...             print(proc.info)
# ...             return True
# ...     return False
# ...
# >>> print(running_process("python"))
# {'cwd': 'c:\\Users\\DELL\\Desktop\\turotial', 'name': 'python.exe'}
# True
# >>> def running_process(name):
# ...     for proc in psutil.process_iter(["name","cwd","num_handles","threads"]):
# ...         if name.lower() in proc.info["name"].lower():
# ...             print(proc.info)
# ...             return True
# ...     return False
# ...
# >>>
# >>> print(running_process("python"))
# {'num_handles': 184, 'cwd': 'c:\\Users\\DELL\\Desktop\\turotial', 'threads': [pthread(id=32344, user_time=1.578125, system_time=0.28125), pthread(id=2344, user_time=0.015625, system_time=0.0), pthread(id=10140, user_time=0.03125, system_time=0.0)], 'name': 'python.exe'}
# True
# >>>

# >>> for pid in ppid:

# ...     proc = psutil.Process(pid)
# ...     print(f"{pid}: {proc.name()} ,{proc.status}, {proc.cpu_percent(interval=1)}")
# ...     print(proc.memory_percent())

#  def kill_process(name):
# ...     for proc in psutil.process_iter(["pid","name","cwd"]):
# ...         if name.lower() in proc.info["name"].lower():
# ...             print(proc.info["cwd"])
# ...             proc.terminate()
# ...             if proc.is_running():
# ...                 proc.kill()
# ...             return True
# ...     return False


# import psutil
# import subprocess
# import time

# def restart_process_by_name(target_name):
#     restarted = False

#     for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
#         try:
#             name = proc.info['name']
#             if not name:
#                 continue

#             if target_name.lower() in name.lower():
#                 print(f"[INFO] Found {name} (PID {proc.pid})")

#                 if proc.is_running():
#                     print("[INFO] Terminating process...")
#                     proc.terminate()
#                     proc.wait(timeout=5)

#                 print("[INFO] Restarting process...")
#                 if proc.info['cmdline']:
#                     subprocess.run(proc.info['cmdline'])
#                     restarted = True

#         except (psutil.NoSuchProcess, psutil.AccessDenied):
#             continue

#     if not restarted:
#         print("[WARN] Target process not found")

#### my version ---------------------
# def restart_program(target_name):
# ...     import psutil,subprocess
# ...     for pros in psutil.process_iter(["name","pid","cmdline","cwd"]):
# ...         try:
# ...             if target_name.lower() in pros.info["name"]:
# ...                 print(f"\033[32m [INFO] found {pros.info['name']} current dir: {pros.info['cwd']}")
# ...                 if pros.is_running():
# ...                     print("\033[4m \033[31m Terminating Process ........")
# ...                     pros.terminate()
# ...                     pros.wait(timeout=5)
# ...
# ...                 if pros.info["cmdline"]:
# ...                     print("\033[7m \033[34m Restarting process .......")
# ...                     subprocess.run(pros.info["cmdline"])
# ...                 else:
# ...                     print("please check if it is an app ")
# ...
# ...         except(psutil.NoSuchProcess, psutil.AccessDenied):
# ...             continue



#-----------------------------------------------------------------------------
# STAGE 2 — LESSON 13
# System Monitoring & Decision-Based Automation

# Objective:
# Move from process control → system intelligence.

# After this lesson, your code will:

# Observe the system

# Detect abnormal behavior

# React automatically

# This is how monitoring agents, security tools, and watchdogs are built.

# 13.1 What “System Monitoring” Really Means

# Monitoring is not printing numbers.

# Monitoring means:

# Sampling system metrics

# Comparing against thresholds

# Triggering actions

# Logging events

# This applies to:

# Servers

# Workstations

# Security appliances (Snort)

# Background agents

# import psutil
# >>>
# >>> mem = psutil.virtual_memory()
# >>> print(f"current RAM used: {mem.percent}%")
# current RAM used: 75.4%
# >>> if mem.percent > 75:
# ...     print("High memory used")
# ...
# High memory used
# >>>
# >>> if mem.percent > 75:
# ...     print("High memory used")
# ...
# High memory used
# >>> disk = psutil.disk_usage('C:\\')
# >>> print(f"Disk Used: {disk.percent}%")
# Disk Used: 69.7%
# >>> if disk.percent > 90:
# ...     print("[CRITICAL] Disk almost full")
# ...
# >>>
# >>> net1 = psutil.net_io_counters()
# >>> import time
# >>> time.sleep(1)
# >>> net2 = psutil.net_io_counters()
# >>>
# >>> sent = net2.bytes_sent - net1.bytes_sent
# >>> recv = net2.bytes_recv - net1.bytes_recv
# >>>
# >>> print(f"Network sent: {sent} bytes \n Network received: {recv} bytes")
# Network sent: 0 bytes
#  Network received: 0 bytes
# >>> psutil.net_io_counters()
# snetio(bytes_sent=1267322, bytes_recv=624907, packets_sent=5256, packets_recv=864, errin=0, errout=0, dropin=0, dropout=0)
# >>>


#  for pros in psutil.process_iter(['pid','name']):
# ...     try:
# ...         cpu = pros.cpu_percent(interval=1)
# ...         memo = pros.memory_percent()
# ...         if cpu > 50:
# ...             print(f"[WARN] {pros.info['name']} CPU: {cpu}%")
# ...         if memo > 20:
# ...             print(f"[WARN] {pros.info['name']} RAM: {memo}%")
# ...     except (psutil.NoSuchProcess, psutil.AccessDenied):
# ...         continue

# Cputime = 85
#  for proc in psutil.process_iter(['pid','name']):
# ...     try:
# ...         if proc.cpu_percent(interval=1) >   Cpulimt:
# ...             print(f"Taking action now ending {proc.info['name']}")
# ...             proc.terminate()
# ...     except( psutil.NoSuchProcess,psutil.AccessDenied):
# ...         pass


###################network checking ###############
# for conn in psutil.net_connections(kind='all'):
# ...     if conn.pid:
# ...         try:
# ...             proc = psutil.Process(conn.pid)
# ...             print(proc.name(), conn.laddr, conn.raddr, conn.status,conn.type)
# ...         except psutil.NoSuchProcess:
# ...             pass

#  for conn in psutil.net_connections(kind='all'):
# ...     if conn.pid:
# ...         try:
# ...             proc = psutil.Process(conn.pid)
# ...             ##print(proc.name(), conn.laddr, conn.raddr, conn.status,conn.type)
# ...             for ps in conn:
# ...                 if conn.laddr and proc.name() == "chrome.exe":
# ...                     print(proc.name(), conn.laddr.port)
# ...         except psutil.NoSuchProcess:
# ...             pass