def calculate_max(total: int):
    if total % 4 == 0:
        return total / 4

    if total % 4 == 2:
        return ((total - 6) / 4) + 1

    raise Exception("Not possible")


def calculate_min(total: int):
    if total % 6 == 0:
        return total / 6

    if total % 6 == 4:
        return ((total - 4) / 6) + 1

    if total % 6 == 2:
        return ((total - 8) / 6) + 2
    raise Exception("Not possible")


def print_test_case(total: int):
    if total < 4:
        print(-1)
        return

    if total % 2 == 1:
        print(-1)
        return

    print(int(calculate_min(total)), int(calculate_max(total)))


def handle_input(input: str):
    [print_test_case(int(l)) for l in input.split("\n")[1:]]


input = "4\n4\n7\n24\n998244353998244352"

handle_input(input)
