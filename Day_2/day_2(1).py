with open("test.txt") as f:
    for line in f:
        program = line.strip()


def get_distance_traveled(program: str) -> int:
    marker = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    current_position = 0

    distance = 0

    for color in program:
        offset = (abs(marker[color] - ((current_position % 6) + 6))) % 6
        next_position = (current_position + 6) - offset
        distance += next_position - current_position
        current_position = next_position

    return distance


print(get_distance_traveled(program))
