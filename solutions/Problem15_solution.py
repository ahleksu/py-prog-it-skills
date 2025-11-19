import sys

def solve(stdin_data: str) -> str:
    n = int(stdin_data.strip())
    result = []
    
    def backtrack(current, open_count, close_count):
        if len(current) == 2 * n:
            result.append(current)
            return
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)
    
    backtrack('', 0, 0)
    return '\n'.join(result)

if __name__ == "__main__":
    data = sys.stdin.read()
    print(solve(data))
