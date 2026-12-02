import os
import sys

root_number = os.getuid()

if root_number == 0:
    print ("Starting scan")
else:
    print("Run with root", file=sys.stderr)
    sys.exit(1)