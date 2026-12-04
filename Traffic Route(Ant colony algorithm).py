
import random

# Travel time matrix
dist = [
    [0, 10, 15, 20],
    [10, 0, 25, 35],
    [15, 35, 0, 30],
    [20, 25, 35, 0]
]

n = len(dist)

# ACO parameters
ants = 20
iterations = 100
alpha = 1
beta = 2
rho = 0.5
Q = 100

# Initialize pheromone
pheromone = [[1.0 for j in range(n)]
             for i in range(n)]

best_route = None
best_cost = float('inf')

# ACO algorithm
for iteration in range(iterations):

    all_routes = []

    for ant in range(ants):

        start = random.randint(0, n - 1)
        route = [start]

        # Construct route
        while len(route) < n:

            current = route[-1]

            unvisited = [i for i in range(n)
                         if i not in route]

            probabilities = []

            for city in unvisited:
                value = (pheromone[current][city] ** alpha) * \
                        ((1 / dist[current][city]) ** beta)
                probabilities.append(value)

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            route.append(next_city)

        # Return to starting location
        route.append(start)

        # Calculate travel time
        cost = sum(dist[route[i]][route[i + 1]]
                   for i in range(n))

        all_routes.append((route, cost))

        if cost < best_cost:
            best_cost = cost
            best_route = route.copy()

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    # Pheromone update
    for route, cost in all_routes:
        for i in range(n):
            a = route[i]
            b = route[i + 1]
            pheromone[a][b] += Q / cost

# Display result
print("Best Traffic Route:", " -> ".join(map(str, best_route)))
print("Minimum Travel Time:", best_cost)

