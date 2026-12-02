import sys

fan_speed = [3000, 900, 1100, 4200]

count = 0
for i in fan_speed:
    if i < 1500:
        count +=1

print(f"slow fans: {count}")
sys.exit(count)