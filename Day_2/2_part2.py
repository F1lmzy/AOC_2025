with open('2.in', 'r') as f:
    input = f.read().replace('\n', ' ')

ranges = [list(map(int, item.split("-"))) for item in input.split(",")]
sum = 0

for low, high in ranges:
    for i in range(int(low), int(high) + 1):
        s = str(i)
        for j in range(2, len(s)+1):
            if len(s)%j == 0 and s[:len(s)//j]*j == s:
                sum += i
                break


print(sum)