with open('1.in', 'r') as f:
    input_data = f.read()
pos = 50
pswd = 0
for rotation in input_data.splitlines():
    dir = rotation[0]
    dist = int(rotation[1:])

    if dir == "L":
        pos = (pos - dist) % 100
    elif dir == "R":    
        pos = (pos + dist) % 100
    if pos == 0:
        pswd += 1


print(pswd)