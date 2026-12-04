
import random

# Distance between cities
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(dist)
POP_SIZE = 6
GENERATIONS = 100
MUTATION_RATE = 0.1

# Calculate total distance
def fitness(route):
    total = 0
    for i in range(n - 1):
        total += dist[route[i]][route[i + 1]]
    total += dist[route[-1]][route[0]]
    return total

# Create initial population
def create_population():
    return [random.sample(range(n), n)
            for _ in range(POP_SIZE)]

# Selection
def selection(population):
    population.sort(key=fitness)
    return population[:2]

# Crossover
def crossover(p1, p2):
    start, end = sorted(random.sample(range(n), 2))
    child = [-1] * n

    child[start:end] = p1[start:end]

    remaining = [city for city in p2 if city not in child]

    j = 0
    for i in range(n):
        if child[i] == -1:
            child[i] = remaining[j]
            j += 1

    return child

# Mutation
def mutation(route):
    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(n), 2)
        route[i], route[j] = route[j], route[i]
    return route

# Genetic Algorithm
population = create_population()

for generation in range(GENERATIONS):
    parents = selection(population)

    new_population = parents[:]

    while len(new_population) < POP_SIZE:
        child = crossover(parents[0], parents[1])
        child = mutation(child)
        new_population.append(child)

    population = new_population

# Best route
best_route = min(population, key=fitness)

print("Best Route:", best_route + [best_route[0]])
print("Minimum Distance:", fitness(best_route))
