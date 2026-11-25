import argparse
import subprocess
import re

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
    """Run lspci -vv for this one bus ID, find its LnkSta line, and print
    the bus ID followed by PASS or FAIL (use link_is_ok to decide)."""
    
    
    cmd=  f"sudo lspci -s {bus_id} -vv | grep -i lnksta"
    command_lspci = subprocess.run(cmd,capture_output=True,text=True,shell=True)
    
    if not link_is_ok(command_lspci.stdout.splitlines()):
        print (f"{bus_id} Fail")
    else:
        print(f"{bus_id} Pass")

def main():
    print("PCIe link check")
    
    parse = argparse.ArgumentParser(description="Check the link speed of the component")
    
    parse.add_argument("component", help="Type the name of the component. EX nvme,mellanox ...")
    args = parse.parse_args()
    print(f"Checking: {args.component.lower()}")
    command = subprocess.run(["lspci"], capture_output=True, text=True)
   
    devices= command.stdout.splitlines()
   
    bus_ID = find_bus_ids(args.component.lower(),devices)
  
    for id in bus_ID:
        check_link(id)

    
if __name__ == "__main__":
    main()