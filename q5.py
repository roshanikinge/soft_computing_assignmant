import numpy as np

class Perceptron:
    def __init__(self, input_size, learning_rate=0.1, epochs=100):
        self.weights = np.zeros(input_size)
        self.bias = 0.0
        self.lr = learning_rate
        self.epochs = epochs

    def activation(self, x):
        return 1 if x >= 0 else -1

    def predict(self, x):
        z = np.dot(self.weights, x) + self.bias
        return self.activation(z)

    def fit(self, X, y):
        for epoch in range(self.epochs):
            errors = 0
            for xi, target in zip(X, y):
                prediction = self.predict(xi)
                update = self.lr * (target - prediction)
                if update != 0:
                    self.weights += update * xi
                    self.bias += update
                    errors += 1
            print(f"Epoch {epoch+1}/{self.epochs}, Errors: {errors}")
            if errors == 0:
                print("Training complete with zero errors.")
                break

X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])


y = np.array([-1, -1, -1, 1])

perceptron = Perceptron(input_size=2, learning_rate=0.1, epochs=10)
perceptron.fit(X, y)

print("\nFinal weights:", perceptron.weights)
print("Final bias:", perceptron.bias)

print("\nPredictions:")
for xi in X:
    print(f"{xi} -> {perceptron.predict(xi)}")
