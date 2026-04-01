#2e92e5f367ea9ef0a53b3a7a207868d4

import subprocess
import time
import random
execute_1 = ["sudo", "apt", "update"]
execute_2 = ["sudo", "apt", "install", "figlet", "-y"]
subprocess.run(execute_1)
subprocess.run(execute_2)
subprocess.run(["clear"])
execute_3 = ["figlet", "Your Computer Is Mine"]
subprocess.run(execute_3)
time.sleep(1)
subprocess.run(["clear"])
execute_4 = ["figlet", "Ransomware Installed"]
subprocess.run(execute_4)
time.sleep(1)
subprocess.run(["clear"])
execute_6 = ["figlet", "Encrypting System"]
try:
    while True:
        line = "".join(random.choice("01 ") for _ in range(10000))
        print(f"\033[31m{line}\033[0m")
        time.sleep(0.005)
        
except KeyboardInterrupt:
    subprocess.run(["clear"])
    time.sleep(2)
    execute_7 = ["figlet", "Encryption Failed"]
    subprocess.run(execute_7)
    time.sleep(1)
    subprocess.run(["clear"])
    execute_8 = ["figlet", "Happy April Fools!"]
    subprocess.run(execute_8)
    
