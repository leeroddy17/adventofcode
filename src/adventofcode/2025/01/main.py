def get_position(file_name: str, starting_position: int = 50) -> int:
	position = starting_position
	password = 0
	turns = open(file_name).read().split('\n')
	for turn in turns:
		value = int(turn[1:])
		if turn[0] == 'L':
			position -= value
		else:
			position += value
		position %= 100

		if position == 0:
			password += 1

	return password


res = get_position('input.txt')
print(res)


def get_position_total(file_name: str, starting_position: int = 50) -> int:
	curr_position = starting_position
	password = 0
	turns = open(file_name).read().split('\n')
	for turn in turns:
		value = int(turn[1:])
		prev_pos = curr_position
		if turn[0] == 'L':
			curr_position -= value
		else:
			curr_position += value

		prev_hundreds = prev_pos // 100
		curr_hundreds = curr_position // 100
		hundreds_diff = abs(curr_hundreds - prev_hundreds)
		password += hundreds_diff

		if turn[0] == 'L':
			password += 1 if curr_position % 100 == 0 else 0
			password -= 1 if prev_pos % 100 == 0 else 0

		prev_pos = curr_position

	return password


res = get_position_total('input.txt')
print(res)


answer_p1 = 0
answer_p2 = 0
pos = 50

turns = open('input.txt').read().split('\n')
for line in turns:
	dir = line[0:1]
	length = int(line[1:])
	previous = pos

	if dir == 'R':
		pos += length
	else:
		pos -= length

	# Part 2: Compare hundreds digits and add difference to answer as it means we crossed 00
	prev_hundreds = previous // 100
	curr_hundreds = pos // 100
	hundreds_diff = abs(curr_hundreds - prev_hundreds)
	answer_p2 += hundreds_diff

	if dir == 'L':
		# Moving left: add 1 if landing exactly on 00, but...
		if pos % 100 == 0:
			answer_p2 += 1
		# ... if we move left on the next turn, we account for the overcounting
		# e.g. 100 to 99 (1 to 0 hundreds) does not cross a hundred boundary
		# since we already counted 100 on the previous turn
		if previous % 100 == 0:
			answer_p2 -= 1

print(f'Answer part 2: {answer_p2}')
