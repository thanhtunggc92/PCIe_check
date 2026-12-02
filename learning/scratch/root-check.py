import os

root_number = os.getuid()

if root_number == 0:
    print ("Disk tools unlocked")
else:
    print("Disk tools need root")