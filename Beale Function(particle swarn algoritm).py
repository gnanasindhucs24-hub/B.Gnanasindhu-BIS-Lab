
import random

# Beale Function
def beale(x, y):
    return ((1.5 - x + x*y)**2 +
            (2.25 - x + x*y**2)**2 +
            (2.625 - x + x*y**3)**2)

# PSO Parameters
particles = 30
iterations = 100
w = 0.5
c1 = 1.5
c2 = 1.5

# Initialize particles
positions = [[random.uniform(-4.5, 4.5),
              random.uniform(-4.5, 4.5)]
             for _ in range(particles)]

velocities = [[0, 0] for _ in range(particles)]

# Initialize personal best
pbest = positions.copy()
pbest_value = [beale(x, y) for x, y in positions]

# Initialize global best
best_index = pbest_value.index(min(pbest_value))
gbest = pbest[best_index].copy()

# PSO Algorithm
for _ in range(iterations):

    for i in range(particles):

        x, y = positions[i]
        value = beale(x, y)

        # Update personal best
        if value < pbest_value[i]:
            pbest_value[i] = value
            pbest[i] = positions[i].copy()

        # Update global best
        if value < beale(*gbest):
            gbest = positions[i].copy()

        # Update velocity and position
        for d in range(2):
            r1 = random.random()
            r2 = random.random()

            velocities[i][d] = (
                w * velocities[i][d]
                + c1 * r1 * (pbest[i][d] - positions[i][d])
                + c2 * r2 * (gbest[d] - positions[i][d])
            )

            positions[i][d] += velocities[i][d]

# Display result
print("Best Position:", gbest)
print("Minimum Value:", beale(*gbest))
