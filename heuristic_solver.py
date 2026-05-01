def solve_heuristic(jobs, machines):
    # Copy capacities (so we don't modify original)
    remaining_capacity = {m["id"]: m["capacity"] for m in machines}

    # Sort jobs by priority (higher first)
    jobs_sorted = sorted(jobs, key=lambda x: -x["priority"])

    assignment = []
    total_cost = 0

    for job in jobs_sorted:
        best_machine = None
        best_cost = float("inf")

        for m in machines:
            if remaining_capacity[m["id"]] >= job["processing_time"]:
                cost = m["cost_per_time"] * job["processing_time"]
                if cost < best_cost:
                    best_cost = cost
                    best_machine = m

        if best_machine is not None:
            assignment.append((job["id"], best_machine["id"]))
            remaining_capacity[best_machine["id"]] -= job["processing_time"]
            total_cost += best_cost
        else:
            # If no machine can take it → skip or penalize
            print(f"Warning: job {job['id']} not assigned")

    return assignment, total_cost