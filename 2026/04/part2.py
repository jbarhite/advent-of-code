with open('input.txt', 'r') as file:
	code = ''.join([line.strip() for line in file])

clashes = [i for i in range(1, len(code)) if any(code[j] != '?' and code[j+i] != '?' and code[j+i] != code[j] for j in range(len(code) - i))]
print(next(i for i in range(1, len(code) + 1) if all(j % i != 0 for j in clashes)))
