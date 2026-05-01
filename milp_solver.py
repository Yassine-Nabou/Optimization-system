from pyomo.environ import *

def solve_milp(jobs, machines):
    model = ConcreteModel()

    J = range(len(jobs))
    M = range(len(machines))

    # Decision variables
    model.x = Var(M, J, domain=Binary)

    # Objective: minimize cost
    def objective_rule(model):
        return sum(
            machines[i]["cost_per_time"] * jobs[j]["processing_time"] * model.x[i, j]
            for i in M for j in J
        )
    model.obj = Objective(rule=objective_rule, sense=minimize)

    # Each job assigned once
    def assignment_rule(model, j):
        return sum(model.x[i, j] for i in M) == 1
    model.assignment = Constraint(J, rule=assignment_rule)

    # Machine capacity
    def capacity_rule(model, i):
        return sum(
            jobs[j]["processing_time"] * model.x[i, j]
            for j in J
        ) <= machines[i]["capacity"]
    model.capacity = Constraint(M, rule=capacity_rule)

    # Solve
    solver = SolverFactory("glpk")  # or "gurobi" if available
    result = solver.solve(model)

    # Extract solution
    assignment = []
    for i in M:
        for j in J:
            if model.x[i, j].value == 1:
                assignment.append((j, i))

    total_cost = model.obj()

    return assignment, total_cost