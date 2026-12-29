import os
from typing import Callable
def get_data(file_name: str = 'data') -> list[str]:
    return [line.strip() for line in open(f"{os.path.dirname(__file__)}/{file_name}", "r").readlines()]
example_data = get_data("data_example")
data = get_data()

def find_known_points(directions: list[str]) -> dict[str, tuple[int, ...]]:
    return {
        parts[0]: tuple([int(value) for value in parts[-1].split(',')])
        for parts in [direction.split(' ') for direction in directions if ' is at ' in direction]
    }

def find_from_points(directions: list[str]) -> dict[str, str]:
    return {
        direction.split(' ')[0]: direction
        for direction in [direction for direction in directions if ' from ' in direction]
    }
    
def find_between_points(directions: list[str]) -> dict[str, str]:
    return {
        direction.split(' ')[0]: direction
        for direction in [direction for direction in directions if ' is between ' in direction]
    }
    
def find_from_point(points: dict[str, tuple[int, ...]], direction: str) -> tuple[int, ...] | None:
    parts = direction.split(' ')
    reference = parts[-1]
    if reference in points:
        offset = parts[-3].split(',')
        return points[reference][0] + int(offset[0]), points[reference][1] + int(offset[1])
    return None
    
def find_between_point(points: dict[str, tuple[int, ...]], direction: str) -> tuple[int, ...] | None:
    parts = direction.split(' ')
    first_reference = parts[-3]
    second_reference = parts[-1]
    if first_reference in points and second_reference in points:
        return int((points[first_reference][0] + points[second_reference][0]) / 2), int((points[first_reference][1] + points[second_reference][1]) / 2)
    return None

def calculate_point(points: dict[str, tuple[int, ...]], direction: str) -> tuple[int, ...] | None:
    if direction.split(' ')[-1] in points:
        print(direction.split(' ')[-1], direction)
    return None

def part_1(directions: list[str]) -> str:
    found_points = find_known_points(directions)
    from_points = find_from_points(directions)
    between_points = find_between_points(directions)
    progress = True
    while 'SHOVEL' not in found_points and progress:
        progress = False
        for point in from_points:
            if point not in found_points:
                location = find_from_point(found_points, from_points[point])
                if location is not None:
                    found_points[point] = location
                    progress = True
        for point in between_points:
            if point not in found_points:
                location = find_between_point(found_points, between_points[point])
                if location is not None:
                    found_points[point] = location     
                    progress = True
    shovel = found_points['SHOVEL']
    if shovel:
        return f'{shovel[0]},{shovel[1]}'
    else:
        raise ValueError('SHOVEL not found')

def run_part(run: Callable[[list[str]], str], expected_result: str) -> str:
    example_result = run(example_data)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    return run([line.strip() for line in open(f"{os.path.dirname(__file__)}/data", "r").readlines()])

if __name__ == "__main__":
    print('part 1:', run_part(part_1, "10185,13797"))