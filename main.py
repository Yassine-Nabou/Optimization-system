import argparse
import time
from Data_generation import generate_data
from milp_solver import solve_milp
from heuristic_solver import solve_heuristic

def main(method):
    jobs, machines = generate_data()

    start = time.time()

    if method == "milp":
        assignment, cost = solve_milp(jobs, machines)
    elif method == "heuristic":
        assignment, cost = solve_heuristic(jobs, machines)
    else:
        raise ValueError("Unknown method")

    runtime = time.time() - start

    print(f"Method: {method}")
    print(f"Cost: {cost}")
    print(f"Runtime: {runtime}")
    print(f"Assignments: {assignment}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--method", choices=["milp", "heuristic"], default="milp")
    args = parser.parse_args()

    main(args.method)