#
# single Perceptron
# formula
# f(x) = wx + b
#      = Weight * Input + Bias
class Preceptron:
    def __init__(self, weight, bias):
        self.weight = weight
        self.bias = bias

    def activate(self, input):
        return (self.weight * input) + self.bias


# init preceptron weight=1, bias=3
myPreceptron = Preceptron(1, 3)

print("Invoking Perceptron with single input:")
print(myPreceptron.activate(2))

print("\nInvoking Perceptron with inputs from -5 to 5:")
for i in range(-5, 6):
  output = myPreceptron.activate(i)
  print(f"Input: {i}, Output: {output}")


# ------
# ------
# ------
# multi Perceptron
# sum(Wi * Xi) = b
# w = weight
# x = input
# b = bias
print("\nCalculating Multi Preceptrons:")
def multi_precptron(w, x, b):
    weighted_sum = 0
    for i in range(len(w)):
      weighted_sum += w[i] * x[i]
    return weighted_sum + b

weights = [0.3, 0.1]
inputs = [10, 100]
bias = 5

# calucalation
# 0.3*10 + 0.1*100 + 5 =
# 3 + 10 + 5 = 18
print(multi_precptron(weights, inputs, bias))
