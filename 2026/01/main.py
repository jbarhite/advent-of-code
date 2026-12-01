import math

def solve(ids):
	return math.prod([x[0] for x in sorted([(id, sum(1 if x == id else 0 for x in ids)) for id in set(ids)], key = lambda x: -x[1])[:3]]) # remove the minus sign for part 2


def main():
	with open('input.txt', 'r') as file:
		input_lines = [line.strip() for line in file]
	ids = [int(line) for line in input_lines]
	ans = solve(ids)
	print(ans)

main()
