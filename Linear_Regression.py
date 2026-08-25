X = [1, 2, 3, 4, 5]
Y = [35, 42, 51, 60, 68]

w = 0
b = 0

learning_rate = 0.01

for epoch in range(1000):

    predictions = []

    # Make prediction for EVERY X
    for x in X:
        prediction = w * x + b
        predictions.append(prediction)

    total_error = 0

    for i in range(len(X)):

        error = Y[i] - predictions[i]

        total_error += error ** 2

    mse = total_error / len(X)

    # Calculate gradients
    gradient_w = 0
    gradient_b = 0

    n = len(X)

    for i in range(n):

        error = Y[i] - predictions[i]

        gradient_w += X[i] * error
        gradient_b += error

    gradient_w = (-2 / n) * gradient_w
    gradient_b = (-2 / n) * gradient_b

    # Update parameters
    w = w - learning_rate * gradient_w
    b = b - learning_rate * gradient_b




# --------------------------------
# FINAL MODEL
# --------------------------------

print("\nTraining finished!")
print("Epoch:",epoch,"Loss:",mse,"w:",w,"b:",b)
print("Final weight:", w)
print("Final bias:", b)


# --------------------------------
# MAKE A NEW PREDICTION
# --------------------------------

new_hours = 8

prediction = w * new_hours + b

print("Prediction for 6 hours:", prediction)