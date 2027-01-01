print('2026 - Day 8')

with open('./2026/Day8/input.txt') as file:
    lines = [line.rstrip() for line in file]

for line in lines:
    print(line)

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])

# seed = 'abcde'
# start = 60
# length = 8

def extend(s,start,length):
    n=1
    while n<start: #len(s)<l:
        print(n)
        s = s[1:] + s[0:n][::-1]

        # s+=s[n-1:n-1+n][::-1]
        n+=1
        # print(s[:length])
    return s

s = extend(seed,start,length)

print(s[:length])

s = extend(seed,start+100000000000000,length)



print('------------------------')
print('Part 1:',0)
print('------------------------')
print('Part 2:',0)
print('------------------------')