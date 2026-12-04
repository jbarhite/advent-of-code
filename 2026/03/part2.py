with open('input.txt', 'r') as file:
	lines = [line.strip() for line in file]

R, C = len(lines), len(lines[0])
ans = 0

for r in range(R):
	for c in range(C):
		if lines[r][c] == '.': continue
		for a in range(1, min(R - r, C - c)):
			for b in range(min(C - c - a, r + 1)):
				if lines[r+a][c+b] == '#' and lines[r-b][c+a] == '#' and lines[r+a-b][c+a+b] == '#':
					ans += 1
# c + b < C --> b < C - c
# r - b >= 0 --> b <= r
# r + a - b >= 0 --> b <= r + a
# c + a + b < C --> b < C - c - a
print(ans)
