
import numpy as np
import random
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Load image dataset
digits = load_digits()
X = digits.data
y = digits.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Cuckoo Search parameters
nests = 10
iterations = 20
pa = 0.25

# Fitness function
def fitness(k):
    k = max(1, min(15, int(round(k))))

    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    return accuracy_score(y_test, prediction)

# Initialize nests
population = [random.randint(1, 15) for _ in range(nests)]

# Lévy flight
def levy_flight():
    return np.random.normal(0, 1)

# Cuckoo Search Algorithm
for _ in range(iterations):

    for i in range(nests):

        new_nest = population[i] + levy_flight()
        new_nest = max(1, min(15, int(round(new_nest))))

        j = random.randint(0, nests - 1)

        if fitness(new_nest) > fitness(population[j]):
            population[j] = new_nest

    # Abandon worst nests
    count = int(pa * nests)

    population.sort(key=fitness, reverse=True)

    for i in range(nests - count, nests):
        population[i] = random.randint(1, 15)

# Find best solution
best_k = max(population, key=fitness)
best_accuracy = fitness(best_k)

print("Best K Value:", best_k)
print("Classification Accuracy:",
      round(best_accuracy * 100, 2), "%")
