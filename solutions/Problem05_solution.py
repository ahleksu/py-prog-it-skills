import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    n = int(lines[0])
    numbers = list(map(int, lines[1].split()))
    return str(max(numbers))

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
