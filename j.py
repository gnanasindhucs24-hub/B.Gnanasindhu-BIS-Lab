
import random

# Calculate fitness (makespan)
def fitness(jobs, machines):
    load = [0] * machines
    schedule = [[] for _ in range(machines)]

    for job in jobs:
        m = load.index(min(load))
        load[m] += job
        schedule[m].append(job)

    return max(load), schedule


# Generate neighboring solution by swapping jobs
def mutate(jobs):
    new_jobs = jobs[:]
    i, j = random.sample(range(len(new_jobs)), 2)
    new_jobs[i], new_jobs[j] = new_jobs[j], new_jobs[i]
    return new_jobs


# Parallel Cellular Algorithm
def parallel_cellular(jobs, machines, cells, iterations):

    n = len(jobs)

    # Initialize population
    population = [
        random.sample(jobs, n) for _ in range(cells)
    ]

    best_solution = None
    best_fitness = float('inf')

    for iteration in range(iterations):

        new_population = []

        # Evaluate all cells
        scores = [fitness(cell, machines)[0]
                  for cell in population]

        # Find best solution
        for i in range(cells):
            if scores[i] < best_fitness:
                best_fitness = scores[i]
                best_solution = population[i][:]

        # Update cells using neighbors
        for i in range(cells):

            left = (i - 1) % cells
            right = (i + 1) % cells

            neighbors = [i, left, right]

            best_neighbor = min(
                neighbors, key=lambda x: scores[x]
            )

            candidate = population[best_neighbor][:]
            candidate = mutate(candidate)

            candidate_fitness = fitness(
                candidate, machines
            )[0]

            # Select the better solution
            if candidate_fitness < scores[i]:
                new_population.append(candidate)
            else:
                new_population.append(population[i][:])

        population = new_population

    # Final best solution
    for cell in population:
        score = fitness(cell, machines)[0]

        if score < best_fitness:
            best_fitness = score
            best_solution = cell[:]

    return best_solution, best_fitness


# Main program
print("PARALLEL CELLULAR JOB SCHEDULING")

n = int(input("Enter number of jobs: "))
jobs = list(map(int, input("Enter job processing times: ").split()))

machines = int(input("Enter number of machines: "))
cells = int(input("Enter number of cells: "))
iterations = int(input("Enter number of iterations: "))

if n < 2 or len(jobs) != n or any(j <= 0 for j in jobs):
    print("Invalid job details")
elif machines <= 0 or cells < 3 or iterations <= 0:
    print("Invalid parameters")
else:
    best, makespan = parallel_cellular(
        jobs, machines, cells, iterations
    )

    time, schedule = fitness(best, machines)

    print("\nBest Job Sequence:", best)
    print("\nMachine-wise Schedule:")

    for i in range(machines):
        print("Machine", i + 1, ":", schedule[i],
              "Total Time:", sum(schedule[i]))

    print("\nMinimum Makespan:", makespan)
