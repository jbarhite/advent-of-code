with open('input.txt', 'r') as file:
	lines = [line.strip().split(': ')[1] for line in file]

seed, start, length = lines[0], int(lines[1]), int(lines[2])

pwd = seed + seed[0]
step = 2
while len(pwd) < start + length:
	pwd += pwd[2 * step - 2 : step - 2 : -1]
	step += 1

print(pwd[start - 1 : start + length - 1])
