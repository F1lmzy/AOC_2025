with open('3.in', 'r') as f:
    input = []
    for line in f:
        input.append(line.rstrip())
total = 0
for bank in input:
    result = []
    start = 0
    
    for pos in range(12):
        remaining = 12 - pos - 1
        end = len(bank) - remaining

        max_digit = -1
        max_idx = -1
        for i in range(start, end):
            if int(bank[i]) > max_digit:
                max_digit = int(bank[i])
                max_idx = i
        
        result.append(str(max_digit))
        start = max_idx + 1
    
    total += int(''.join(result))

print(total)

        