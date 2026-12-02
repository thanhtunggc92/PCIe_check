fan = ["4200", "n/a", "-15"]


for i in fan:
    try:
        num = int(i)
        print(i)
    except ValueError:
        print(f"Bad reading: {i}")

