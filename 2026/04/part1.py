with open('input.txt', 'r') as file:
	lines = [line.strip() for line in file]

ans = 0
for code in lines:
	clashes = [j - i for i in range(len(code) - 1) for j in range(i + 1, len(code)) if code[i] != code[j] and code[i] != '?' and code[j] != '?']
	ans += next(i for i in range(1, len(code) + 1) if all(j % i != 0 for j in clashes))

print(ans)
