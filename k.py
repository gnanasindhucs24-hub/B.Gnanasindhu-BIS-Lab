
import random

# Knapsack details
weights = [2, 3, 4, 5, 9]
profits = [3, 4, 5, 8, 10]
capacity = 10

POP_SIZE = 10
GENERATIONS = 50
MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.8

# Gene expression and fitness evaluation
def fitness(chromosome):
    total_weight = sum(
        weights[i] * chromosome[i]
        for i in range(len(weights))
    )

    total_profit = sum(
        profits[i] * chromosome[i]
        for i in range(len(profits))
    )

    if total_weight > capacity:
        return 0

    return total_profit


# Initialize population
def create_population():
    return [
        [random.randint(0, 1) for _ in weights]
        for _ in range(POP_SIZE)
    ]


# Selection
def selection(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)


# Crossover
def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, len(weights) - 1)

        child = parent1[:point] + parent2[point:]
        return child

    return parent1[:]


# Mutation
def mutation(chromosome):
    for i in range(len(chromosome)):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome


# Gene Expression Algorithm
def gene_expression():
    population = create_population()

    best_solution = None
    best_profit = 0

    for generation in range(GENERATIONS):

        new_population = []

        for chromosome in population:
            score = fitness(chromosome)

            if score > best_profit:
                best_profit = score
                best_solution = chromosome[:]

        for _ in range(POP_SIZE):
            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)
            child = mutation(child)

            new_population.append(child)

        population = new_population

    # Check final population
    for chromosome in population:
        score = fitness(chromosome)

        if score > best_profit:
            best_profit = score
            best_solution = chromosome[:]

    return best_solution, best_profit


# Main program
solution, profit = gene_expression()

total_weight = sum(
    weights[i] * solution[i]
    for i in range(len(weights))
)

print("KNAPSACK USING GENE EXPRESSION ALGORITHM")
print("Weights:", weights)
print("Profits:", profits)
print("Knapsack Capacity:", capacity)

print("\nBest Solution:", solution)
print("Selected Items:")

for i in range(len(solution)):
    if solution[i] == 1:
        print("Item", i + 1,
              "Weight:", weights[i],
              "Profit:", profits[i])

print("\nTotal Weight:", total_weight)
print("Maximum Profit:", profit)
