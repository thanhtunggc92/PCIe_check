def link_speed_check(lspeed):
    return lspeed >=16


# print(f"link_8_check:{link_speed_check(8)}")

# print(f"link_16_check:{link_speed_check(16)}")

# print(f"link_32_check:{link_speed_check(32)}")



def link_width_check(lnkcap, lnksta):
    return lnkcap > lnksta


print (f"checking 4 and 4 : {link_width_check(4,4)}")

print (f"checking 4 and 1 : { link_width_check(4,1)}")
print (f"checking 16 and 8 : { link_width_check(16,8)}")