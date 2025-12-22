with open('3.in', 'r') as f:
    input = []
    for line in f:
        input.append(line.rstrip())
total = 0
for bank in input:
    b1 = 0
    b2 = 0
    pos = 0
    for i in range(len(bank)-1):
        if int(bank[i]) > b1:
            b1 = int(bank[i])
            pos = i
    for j in range(pos+1, len(bank)):
        if int(bank[j]) > b2:
            b2 = int(bank[j])
    
                
    total += b1*10 + b2
print(total)

        