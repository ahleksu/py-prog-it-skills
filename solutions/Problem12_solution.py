import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    n = int(lines[0])
    numbers = list(map(int, lines[1].split()))
    num_set = set(numbers)
    max_length = 0
    for num in num_set:
        if num - 1 not in num_set:
            current = num
            length = 1
            while current + 1 in num_set:
                current += 1
                length += 1
            max_length = max(max_length, length)
    return str(max_length)

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
