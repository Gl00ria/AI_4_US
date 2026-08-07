import torch
import torch.nn as nn

class MLP(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden = nn.Linear(2, 2)
        self.relu = nn.ReLU()
        self.output = nn.Linear(2,1)

    def forward(self, x):
        x = self.hidden(x)
        x = self.relu(x)
        x = self.output(x)
        return x

    def setup(self):
        with torch.no_grad():
            self.hidden.weight.copy_(torch.tensor([[1.2, 0.5], [-0.5, 1.0]]))
            self.hidden.bias.copy_(torch.tensor([0.0, 0.3]))
            self.hidden.weight.copy_(torch.tensor([1.0, 0.8]))
            self.hidden.bias.copy_(torch.tensor([0.0]))

model = MLP()
model.setup()

print(model(torch.tensor([1.0, 0.5])), "\n")

print("A | B | XOR")
print("--+---+----")
for a, b in [(0,0), (0,1), (1,0), (1,1)]:
    y = model(torch.tensor([float(a), float(b)])).item()
    print(f"{a} | {b} | {y:.0f}")

