import sys

def solve(stdin_data: str) -> str:
    lines = stdin_data.strip().split('\n')
    n, target = map(int, lines[0].split())
    nums = list(map(int, lines[1].split()))
    possible_sums = {0}
    for num in nums:
        new_sums = set()
        for s in possible_sums:
            new_sums.add(s + num)
        possible_sums.update(new_sums)
    return "YES" if target in possible_sums else "NO"

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
