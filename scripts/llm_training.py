#
# taken from (https://colab.research.google.com/drive/1WrNVId17Rk555jqhdsydT1bZLgWhe46c#scrollTo=fab9b6aa)
# by JustinAngle
#
# from collections import Counter
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Dataset, Subset
from sklearn.model_selection import train_test_split

# generate a dataset
dataset = []
for a in range(100):
    for b in range(100):
        result = (a + b) % 5
        dataset.append((a, b, result))

##  sanity Check
# print(f"Dataset size: {len(dataset)}")
# print()
# print("First 12 samples:")
# for a, b, r in dataset[:12]:
#     print(f"  A={a:2d}  B={b:2d}  →  ({a}+{b}) % 5 = {r}")
# # Output class balance
# counts = Counter(r for _, _, r in dataset)
# print(f"\nClass distribution: {dict(sorted(counts.items()))}")
# print("(perfectly balanced — as all things should be)")

class Mod5MLP(nn.Module):
    def __init__(self, hidden1=32, hidden2=16):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(200, hidden1),
            nn.ReLU(),
            nn.Linear(hidden1, hidden2),
            nn.ReLU(),
            nn.Linear(hidden2, 5),
        )

    def forward(self, x):
        return self.net(x)

model = Mod5MLP()
print(model, '\n')

class Mod5Dataset(Dataset):
    def __init__(self, data):
        self.data = data

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        a, b, result = self.data[idx]
        x = torch.zeros(200)
        x[a] = 1.0
        x[100 + b] = 1.0
        return x, result

full_dataset = Mod5Dataset(dataset)
indices = list(range(len(full_dataset)))

train_indices, validation_indices = train_test_split(
    indices,
    test_size=0.3, # hold back 30% test dataset
    random_state=42,
    shuffle=True
)

train_dataset = Subset(full_dataset, train_indices)
val_dataset = Subset(full_dataset, validation_indices)

print(f"Train         :{len(train_dataset):,}")
print(f"Validation    :{len(val_dataset):,}")


# looks at the dataset you give it to check how well it did
def calculate_accuracy(model, dataloader):
    model.eval()
    correct = total = 0
    with torch.no_grad():
        for x, y , in dataloader:
            preds = model(x).argmax(dim=1)
            correct += (preds == y).sum().item()
            total += y.size(0)
    return correct /total

# lr = Learning Rate
def train_model(model, train_ds, val_ds, lr=1e-3, batch_size=32, max_epochs=50):
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_loader   = DataLoader(val_ds,   batch_size=batch_size)

    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    criterion = nn.CrossEntropyLoss()

    history = {"epoch": [], "loss": [], "train_accuracy": [], "val_accuracy": []}

    # show the data over and over again till the model learns it a 100%
    for epoch in range(1, max_epochs + 1):
        model.train()
        running_loss = 0.0
        for x, y in train_loader:
            # for each data set patch
            # 1. Zero the gradients
            # 2. Check loss function
            # 3. Run Backpropagation
            optimizer.zero_grad()
            loss = criterion(model(x), y)
            loss.backward()
            optimizer.step()
            running_loss += loss.item()

        avg_loss  = running_loss / len(train_loader)
        train_accuracy = calculate_accuracy(model, train_loader)
        val_accuracy   = calculate_accuracy(model, val_loader)

        history["epoch"].append(epoch)
        history["loss"].append(avg_loss)
        history["train_accuracy"].append(train_accuracy)
        history["val_accuracy"].append(val_accuracy)

        #if epoch % 20 == 0 or val_accuracy == 1.0:
        print(f"Epoch {epoch:3d}  │  Loss {avg_loss:.4f}  │  "
              f"Train {train_accuracy:.1%}  │  Val {val_accuracy:.1%}")

        if val_accuracy == 1.0:
            print(f"\n✅  Perfect Validation Accuracy at epoch {epoch}!")
            break

    return history

model = Mod5MLP()
history = train_model(model, train_dataset, val_dataset, lr=1e-3, batch_size=32)

# train a fresh model for each 'Learning Rate' to record how many epochs it takes to hit
# 100% validation accuracy
# less = less compute time which is what we want to save $$$
# max_epochs=25, we don't wanna go all the day running over and over again
def epochs_to_converge(lr, batch_size=32, max_epochs=25, hidden1=32, hidden2=16):
    print(f"\nStarting run with LR = {lr:.0e}, bs={batch_size}, h1={hidden1}, h2={hidden2}")
    mdl = Mod5MLP(hidden1=hidden1, hidden2=hidden2)
    history = train_model(mdl, train_dataset, val_dataset, lr=lr, batch_size=batch_size, max_epochs=max_epochs)

    if history["val_accuracy"][-1] == 1.0:
        return history["epoch"][-1]
    print("Model did not converge")
    return max_epochs

# Ten 'Learning Raes' spanning "way too small" to "way too big"
learning_rates = [1e-5, 5e-5, 1e-4, 5e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 3e-1]

lr_results = {}
for lr in learning_rates:
    ep = epochs_to_converge(lr)
    lr_results[lr] = ep
    tag = f"{ep} epochs" if ep < 500 else "DID NOT CONVERGE"
    print(f"  LR = {lr:.0e}  →  {tag}")

