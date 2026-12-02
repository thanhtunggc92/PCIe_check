import argparse
import subprocess
import re
import sys
import os

def find_bus_ids(component, lines):
    bus_ID=[]
    for c in lines:
            if  component in c.lower():
    
                line= c.split()
                bus_ID.append(line[0])
    return bus_ID

def link_is_ok(lnksta_line):
    
    #for i in lnksta_line:
        # cmd=  f"sudo lspci -s {i} -vv | grep -i lnksta"
        
        # command = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        #result += command.stdout
    pattern = re.compile(r"^\s*LnkSta:")
    for line in lnksta_line:
        
        if pattern.match(line):

            if "downgraded" in line:
                return False
           
                
            else:
                return True
    print("LnkSta line not found")
    return False
            
        
   

def check_link(bus_id):
    """Run lspci -vv for this one bus ID, find its LnkSta line, and
    give back whether the link is OK (use link_is_ok to decide).
    It no longer prints anything: main() will do the printing."""


    cmd=  f"sudo lspci -s {bus_id} -vv | grep -i lnksta"
    command_lspci = subprocess.run(cmd,capture_output=True,text=True,shell=True)

    return link_is_ok(command_lspci.stdout.splitlines())
def root_check():
    root_number = os.getuid()
    if root_number == 0:
        return True
    else:
        return False

def main():
    print("PCIe link check")
    
    parse = argparse.ArgumentParser(description="Check the link speed of the component")
    
    parse.add_argument("component", help="Type the name of the component. EX nvme,mellanox ...")
    args = parse.parse_args()
   
    if not root_check():
        print("You are not in root. Please rerun the command in root", file=sys.stderr)
        sys.exit(-2)
    print(f"Checking: {args.component.lower()}")
    
    try:
        command = subprocess.run(["lspci"], capture_output=True,text=True)
        devices= command.stdout.splitlines()
    except FileNotFoundError:
        print("lspci command has not installed",file=sys.stderr)
        sys.exit(-3)
    bus_ID = find_bus_ids(args.component.lower(),devices)

    
    if len(bus_ID) <1 :
        print("No busID was found. Please try a different keyword", file= sys.stderr)
        sys.exit(-1)
    fail_id_list= []
    pass_count=0
    fail_count=0
    for id in bus_ID:
        if check_link(id):
            print(id, "Pass")
            pass_count +=1
        else:
            fail_id_list.append(id)
            print(id, "Fail")
            fail_count +=1

    if fail_count == 0:
        print(f"Total test pass: {pass_count}")
        sys.exit(0)
    else:
        print(f"Total the test failed: {fail_count}/{len(bus_ID)}")
        failed_id_str = ",".join(fail_id_list)
        print(f"Here is the busID failed: {failed_id_str}")
        sys.exit(fail_count)

    

if __name__ == "__main__":
    main()