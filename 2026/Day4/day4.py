print('2026 - Day 4')

with open('./2026/Day4/input.txt') as file:
    lines = [line.rstrip() for line in file]

def findinst(code):
    for n in range(1,len(code)+1):
        for i in range(n):
            # For a given length of instruction, check that 
            # each position in the instruction hits only hits
            # the same letter or a wildcard when repeated.
            # If the check holds for the entire code, that's 
            # length is the answer
            if len(set([c for c in code[i::n] if c!='?']))==1:
                continue
            if ''.join(list(set(c for c in code[i::n]))) == '?':
                continue
            else:
                break
        else:
            return n

p1 = sum([findinst(code) for code in lines])

p2 = findinst(''.join(lines))

print('------------------------')
print('Part 1:',p1)
print('------------------------')
print('Part 2:',p2)
print('------------------------')