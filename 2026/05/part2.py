def press(button, num):
	if len(button) == 3:
		return 10 * num + int(button[1])
	elif button[1] == '*':
		return num * int(button[2])
	elif button[1] == '/':
		return int(num / int(button[2]))
	elif '->' in button:
		return int(str(num).replace(str(button[1]), str(button[4])))
	elif button == '[oct]':
		return int(str(oct(num))[2:])
	elif button == '[bksp]':
		return int(num / 10)

with open('input.txt', 'r') as file:
	lines = [line.strip() for line in file]

buttons = lines[0].split()
reachable = [False for i in range(10000)]
reachable[0] = True
queue = [0]

while len(queue) > 0:
	num = queue.pop(0)
	new_nums = [press(button, num) for button in buttons]
	for num in new_nums:
		if num < 10000 and not reachable[num]:
			reachable[num] = True
			queue.append(num)

print(sum(i for i in range(10000) if reachable[i]))
