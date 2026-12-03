with open('input.txt', 'r') as file:
	inp = [line.strip() for line in file][0]

print(sum([("roygbv".find(inp[i]) - "roygbv".find(('r' + inp)[i]) - 1) % 6 + 1 for i in range(len(inp))]))
