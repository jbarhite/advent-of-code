with open('input.txt', 'r') as file:
	lines = [line.strip() for line in file]

R, C = len(lines), len(lines[0])
print(sum([len([s for s in range(1, min(R - r, C - c)) if lines[r][c] == '#' and lines[r+s][c] == '#' and lines[r][c+s] == '#' and lines[r+s][c+s] == '#']) for r in range(R) for c in range(C)]))
