import sys
from collections import Counter

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    n = int(lines[0])
    numbers = list(map(int, lines[1].split()))
    counter = Counter(numbers)
    max_freq = max(counter.values())
    modes = [num for num, freq in counter.items() if freq == max_freq]
    return str(min(modes))

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
