try:
    with open ("learning/scratch/fan-speeds.txt") as f:
        fan= f.readline()



    for i in fan:
        print(i)
except FileNotFoundError:
    print("No such file: fan-speeds.txt")
finally:
    print("Done")