class Linear_Regression:
    def __init__(self,learning_rate=0.01,epochs=1000) :
        self.learning_rate= learning_rate
        self.epochs=epochs

        self.w=0
        self.b=0

    def predict(self,X):
        predictions=[]
        for x in X:
            prediction= self.w * x + self.b

            predictions.append(prediction)

        return predictions

    def fit(self, X,y):

        n = len(X)

        for epoch in range(self.epochs):
            predictions= self.predict(X)

            gradient_w= 0
            gradient_b= 0

            for i in range(n):
                error= y[i] - predictions[i]

                gradient_w += X[i] * error

                gradient_b += error

            gradient_w = (-2/n)* gradient_w
            gradient_b = (-2/n)* gradient_b

            self.w=(self.w - self.learning_rate * gradient_w)

            self.b=(self.b - self.learning_rate * gradient_b)


X = [1, 2, 3, 4, 5]
y = [35, 42, 51, 60, 68]

model = Linear_Regression(
    learning_rate=0.01,
    epochs=1000
)

model.fit(X, y)

print("Weight:", model.w)
print("Bias:", model.b)

print(
    "Prediction:",
    model.predict([6])
)


        