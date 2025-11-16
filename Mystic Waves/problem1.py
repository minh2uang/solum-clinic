from typing import cast


def calculate_total_energy(x: int, n: int):
    # If n is odd then total energy = x. If n is even then total energy = 0
    if n % 2 == 0:
        return 0
    return x


def test_cases(input: str):
    number_of_testcases = input.split("\n")[0]
    test_cases = [
        (int(i.split(" ")[0]), int(i.split(" ")[1])) for i in input.split("\n")[1:]
    ]
    [
        print(calculate_total_energy(test_case[0], test_case[1]))
        for test_case in test_cases
    ]


input = "4\n1 4\n2 5\n3 6\n4 7"

test_cases(input)
