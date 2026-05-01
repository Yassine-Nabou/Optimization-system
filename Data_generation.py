import random

def generate_data(num_jobs=20, num_machines=5):
    jobs = []
    for j in range(num_jobs):
        job = {
            "id": j,
            "processing_time": random.randint(1, 10),
            "priority": random.randint(1, 5),
            "deadline": random.randint(5, 20)
        }
        jobs.append(job)

    machines = []
    for i in range(num_machines):
        machine = {
            "id": i,
            "capacity": random.randint(20, 50),
            "cost_per_time": random.uniform(1.0, 5.0)
        }
        machines.append(machine)

    return jobs, machines


if __name__ == "__main__":
    jobs, machines = generate_data()
    print("Jobs:", jobs)
    print("Machines:", machines)