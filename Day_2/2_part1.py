with open('2.in', 'r') as f:
    input = f.read().replace('\n', ' ')

ranges = [list(map(int, item.split("-"))) for item in input.split(",")]
sum = 0

for low, high in ranges:
    for i in range(int(low), int(high) + 1):
        s = str(i)
        if len(s)%2 == 0 and s[:len(s)//2]*2 == s:
            sum += i


print(sum)