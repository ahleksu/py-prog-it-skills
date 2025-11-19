#!/usr/bin/env python3
"""
IT Skills Olympics 2025 - Python Programming Category
Main test runner for individual problem solutions

Usage:
    python main.py ProblemXX < input.txt
    echo "input data" | python main.py ProblemXX

Examples:
    echo "5 3" | python main.py Problem01
    python main.py Problem07 < test_input.txt
"""

import sys
import importlib


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py ProblemXX", file=sys.stderr)
        print("Example: echo '5 3' | python main.py Problem01", file=sys.stderr)
        sys.exit(1)
    
    problem_name = sys.argv[1]
    
    # Remove 'Problem' prefix if present and get number
    if problem_name.startswith("Problem"):
        problem_num = problem_name[7:]
    else:
        problem_num = problem_name
    
    # Construct module name
    module_name = f"solutions.Problem{problem_num.zfill(2)}_solution"
    
    try:
        # Import the solution module
        solution_module = importlib.import_module(module_name)
        
        # Read stdin
        input_data = sys.stdin.read()
        
        # Call solve function
        if hasattr(solution_module, 'solve'):
            result = solution_module.solve(input_data)
            print(result)
        else:
            print(f"Error: {module_name} does not have a solve() function", file=sys.stderr)
            sys.exit(1)
            
    except ImportError as e:
        print(f"Error: Could not import {module_name}", file=sys.stderr)
        print(f"Make sure the solution file exists: solutions/Problem{problem_num.zfill(2)}_solution.py", file=sys.stderr)
        print(f"Details: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error running solution: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

