
def read_input(file_name: str):
    with open(file_name) as f:
        entries = [line.strip() for line in f]
    return entries


puzzle_input= read_input("day1.txt")

starting_position = 50
password = 0
rotations = puzzle_input


def get_new_position(current_position, rotation):
    if rotation[0] == "L":
        if current_position - int(rotation[1:])%100 < 0:
            position = 100 - abs(current_position - int(rotation[1:])%100)
        else:
            position = current_position - int(rotation[1:])%100

    else:
        if current_position + int(rotation[1:])%100 >= 100:
            position = current_position + int(rotation[1:])%100 - 100
        else:
            position = current_position + int(rotation[1:])%100
    return position

# Part 1    
current_position = starting_position
for rotation in rotations:
    current_position = get_new_position(current_position, rotation)
    if current_position == 0:
        password += 1
print(f"PASSWORD: {password}")
    

