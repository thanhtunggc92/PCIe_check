from pcie_check import find_bus_ids, link_is_ok
import re
import subprocess


with open ("samples/lspci_laptop.txt") as f:
    lspci = f.read()

devices = lspci.splitlines()
# test_result=[]
# for i in devices:
#     if "bridge" in i.lower():
#         line= i.split()
#         test_result.append(line[0])
# print(test_result)

bus_id=['00:00.0', '00:06.0', '00:1c.0', '00:1c.7', '00:1f.0']
print(devices)
def test_pcie_link ():

    assert find_bus_ids("bridge",devices) == bus_id


def test_link():

   
    
    
    assert link_is_ok(devices) == False
    assert link_is_ok ("(downgraded)") == False
with open ("samples/lspci_0200_output.txt") as f:
    lspci_id= f.read()
lspci_command = lspci_id.splitlines()
def test_healthy_link():
    assert link_is_ok(lspci_command) is True

with open ("samples/lspci_speed_downgraded.txt") as f:
    lspci_id= f.read()
lspci_speed_downgraded = lspci_id.splitlines()
def test_speed_downgraded():
    assert link_is_ok (lspci_speed_downgraded) ==False

with open ("samples/lspci_width_downgraded.txt") as f:
    lspci_id= f.read()
lspci_width_downgraded = lspci_id.splitlines()

   

def test_width_downgraded():
    assert link_is_ok (lspci_width_downgraded) ==False

with open ("samples/lspci_not_root.txt") as f:
    lspci_id= f.read()
lspci_no_root = lspci_id.splitlines()

def test_not_root():
     assert link_is_ok (lspci_no_root) ==False


def test_no_match():
    assert find_bus_ids("google",devices) == []
