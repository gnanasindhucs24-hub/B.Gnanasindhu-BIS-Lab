
import random

# Network graph (node: [(neighbor, cost)])
graph = {
    0: [(1, 4), (2, 3)],
    1: [(0, 4), (2, 2), (3, 5)],
    2: [(0, 3), (1, 2), (3, 4), (4, 6)],
    3: [(1, 5), (2, 4), (4, 2), (5, 2)],
    4: [(2, 6), (3, 2), (5, 4), (6, 5)],
    5: [(3, 2), (4, 4), (6, 2)],
    6: [(4, 5), (5, 2)]
}

source = 0
destination = 6

# GWO parameters
wolves = 20
iterations = 100

# Calculate path cost
def fitness(path):
    cost = 0
    for i in range(len(path) - 1):
        for node, weight in graph[path[i]]:
            if node == path[i + 1]:
                cost += weight
                break
    return cost

# Generate a valid path using guided random DFS
def create_path(guides=[]):
    path = [source]

    def dfs(current):
        if current == destination:
            return True

        neighbors = graph[current][:]
        random.shuffle(neighbors)

        # Give preference to leader paths
        def score(edge):
            node, weight = edge
            bonus = sum(
                1 for g in guides
                if current in g and
                g.index(current) + 1 < len(g) and
                g[g.index(current) + 1] == node
            )
            return (1 + bonus) / weight

        neighbors.sort(key=score, reverse=True)

        for node, weight in neighbors:
            if node not in path:
                path.append(node)

                if dfs(node):
                    return True

                path.pop()

        return False

    dfs(source)
    return path

# Initialize wolves
population = [create_path() for _ in range(wolves)]

best_path = None
best_cost = float('inf')

# Grey Wolf Optimizer
for iteration in range(iterations):

    population.sort(key=fitness)

    # Alpha, Beta and Delta wolves
    alpha = population[0]
    beta = population[1]
    delta = population[2]

    if fitness(alpha) < best_cost:
        best_cost = fitness(alpha)
        best_path = alpha.copy()

    # Update wolf positions
    new_population = [alpha.copy(), beta.copy(), delta.copy()]

    while len(new_population) < wolves:
        guides = [alpha, beta, delta]
        new_path = create_path(guides)
        new_population.append(new_path)

    population = new_population

# Display result
print("Source Node:", source)
print("Destination Node:", destination)
print("Optimal Path:", best_path)
print("No. of Hops:", len(best_path) - 1)
print("Total Routing Cost:", best_cost)
