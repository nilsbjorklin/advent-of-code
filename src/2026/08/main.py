from math import ceil, sqrt
import os
from typing import Callable

def get_data(file_name: str = 'data') -> list[str]:
    return [line.strip() for line in open(f"{os.path.dirname(__file__)}/{file_name}", "r").readlines()]
example_data = get_data("data_example")
data = get_data()

def parse_data(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].split(': ')[1]
    start = int(lines[1].split(': ')[1])
    length = int(lines[2].split(': ')[1])
    return seed, start, length

def extend_password(data: tuple[str, int, int], req_len: int) -> str:
    seed = data[0]
    password = data[0]
    print(password.__len__())
    step = 0
    print('step needed:', extend_step_required(seed.__len__(), req_len))
    while password.__len__() <= req_len:
        password_ending = password[step:step*2 + 1][::-1]
        print('Step', step, ':', password.__len__() - seed.__len__(), (password + password_ending).__len__() - seed.__len__())
        password_at_step(step + 1)
        password = password + password_ending
        step += 1  
    return password

def password_at_step(step:int) -> None:
    indexes = list(range((step - 1)*2, step - 2, -1))
    print('Step', step, ':', (step * (step + 1)/2), indexes.__len__(), indexes)

def extend_step_required(seed_len: int, index: int) -> int:
    return ceil((sqrt(8*index + 1 - seed_len) - 2) / 2)

def part_1(lines: list[str]) -> str:
    data = parse_data(lines)
    start = data[1] - 1
    end = start + data[2]
    password = extend_password(data, end)
    return password[start: end]

def part_2(lines: list[str]) -> str:
    data = parse_data(lines)
    start = data[1] - 1 + 100000000000000
    end = start + data[2]
    password = extend_password(data, end)
    return password[start: end]

def run_part(run: Callable[[list[str]], str], expected_result: str) -> str:
    example_result = run(example_data)
    if( example_result != expected_result):
        raise ValueError(f'Expected example result to be {expected_result} but got {example_result}')
    return ""#run(data)

if __name__ == "__main__":
    print('part 1:', run_part(part_1, 'dceacbed'))
    #print('part 2:', run_part(part_2, 'edebcaac'))