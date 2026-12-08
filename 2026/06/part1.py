from math import sqrt

with open('input.txt', 'r') as file:
	lines = [line.strip() for line in file]

# Read the input and make a list of the edges

edges = []
for line in lines:
	start = line[:line.find('-')]
	for end in line[line.find('-') + 1:].split(','): edges.append([int(start), int(end)])

# Make a list of the vertices and which other vertices they're connected to

max_vertex_label = max(max(e[0], e[1]) for e in edges)
vertices = [[] for i in range(max_vertex_label + 1)] 
for e in edges:
	if e[1] not in vertices[e[0]]: vertices[e[0]].append(e[1])
	if e[0] not in vertices[e[1]]: vertices[e[1]].append(e[0])

# Set up the grid and fill in identify three vertices in the top-left corner

V = len([v for v in vertices if len(v) > 0])
N = int(sqrt(V))
grid = [[-1 for c in range(N)] for r in range(N)]
grid[0][0] = next(i for i in range(len(vertices)) if len(vertices[i]) == 2)
grid[0][1] = vertices[grid[0][0]][0]
grid[1][0] = vertices[grid[0][0]][1]

# Fill in left half of top row of grid

for c in range(2, int(N / 2) + 1):
	grid[0][c] = next(v for v in vertices[grid[0][c-1]] if len(vertices[v]) == 3 and grid[0][c-2] != v)

# Fill in rest of top-left quadrant of grid

for r in range(1, int(N / 2) + 1):
	if r > 1:
		grid[r][0] = next(v for v in vertices[grid[r-1][0]] if len(vertices[v]) == 3 and grid[r-2][0] != v)
	for c in range(1, int(N / 2) + 1):
		grid[r][c] = next(v for v in vertices[grid[r][c-1]] if v in vertices[grid[r-1][c]] and grid[r-1][c-1] != v)

print(grid[int(N / 2)][int(N / 2)])
