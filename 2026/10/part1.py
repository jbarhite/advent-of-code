def solve(case):
	M, N = len(case), len(case[0])
	# [coordinates, neighbors, distance from start, visited]
	nodes = [[[(r, c), [], 100000, False] for c in range(N)] for r in range(M)]
	robots = []
	shelters = []

	for r in range(M):
		for c in range(N):
			if case[r][c] == '@': robots.append((r, c))
			if case[r][c] == 'S': shelters.append((r, c))
			if case[r][c] in '.S@':
				if r > 0 and case[r-1][c] in '.S@': nodes[r][c][1].append((r-1, c))
				if r < M - 1 and case[r+1][c] in '.S@': nodes[r][c][1].append((r+1, c))
				if c > 0 and case[r][c-1] in '.S@': nodes[r][c][1].append((r, c-1))
				if c < N - 1 and case[r][c+1] in '.S@': nodes[r][c][1].append((r, c+1))

	for robot in robots:
		nodes[robot[0]][robot[1]][2] = 0

	unvisited = [(r, c) for r in range(M) for c in range(N)]
	current = min(unvisited, key = lambda node: nodes[node[0]][node[1]][2])
	for neighbor in nodes[current[0]][current[1]][1]:
		print(neighbor)

	return sum(nodes[robot[0]][robot[1]][2] for robot in robots)

with open('input.txt', 'r') as file:
	lines = [line.strip() for line in file]

ans = 1
case = []
for i in range(len(lines)):
	if lines[i] != "":
		case.append(lines[i])
	if lines[i] == "" or i == len(lines) - 1:
		ans *= solve(case)
		case = []
		break

print(ans)
