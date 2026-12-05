from itertools import product

with open('input.txt', 'r') as file:
	lines = [line.strip() for line in file]

buttons = lines[0].split()
nums = set()

for seq in product(buttons, repeat = 3):
	num = 0
	for button in seq:
		if len(button) == 3:
			num = 10 * num + int(button[1])
		elif button[1] == '*':
			num *= int(button[2])
		elif button[1] == '/':
			num = int(num / int(button[2]))
		elif '->' in button:
			num = int(str(num).replace(str(button[1]), str(button[4])))
		elif button == '[oct]':
			num = int(str(oct(num))[2:])
		elif button == '[bksp]':
			num = int(num / 10)
	nums.add(num)

print(nums)
print(sum(nums))
