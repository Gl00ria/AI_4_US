#### What is Multi-Layer Perceptrons 'MLP' OR Feed-Forward Networks 'FFN'?

Remember [Preceptrons AKA Neurons](00_preceptrons.md)? good... its the same but stacked/chained.

![MLP OR FFN](../assets/MLP.png)

Note the Image above:

1. The First Layer called **Input Layer**
2. The Last Layer called **Output Layer**
3. Anything in between called **Hidden Layer**

---

#### How to calculate Preceptrons?

- The formula:

```python
# easy peasy!
# sum(Wi * Xi) = b
# w = weight
# x = input
# b = bias

Small scripty to do the mathy (https://github.com/Gl00ria/AI_4_US/blob/main/scripts/preceptron.py).

```

### Clear up some confusion

Yes, MLP = FFN. Yet these two are being used interchangeably. One thing I encountered is this sentence **(Use Two FFNs in an MLP)**... well, this got me flipping!!! anyway, after knocking it down a bit, I came to the following conclusion:

```
d_model
   │
Linear (upsample) --> 1st FFN
d_model → d_ff
   │
Activation
   │
Linear (downsample) --> 2nd FFN
d_ff → d_model
   │
Output
```

Above you see 2 new terms:

- **d_model:** This is the model's hidden size (token embedding)
- **d_ff:** The hidden size of 'MLP/FNN', Because these arrays/dimensions expand during the process. Think of it as a "Scratch pad", they expand to do something then go back to normal.

#### Something to have fun with

- [3D FNN](https://adamharley.com/nn_vis/cnn/3d.html)
- [FNN Playground](https://playground.tensorflow.org/#activation=tanh&batchSize=10&dataset=circle&regDataset=reg-plane&learningRate=0.03&regularizationRate=0&noise=0&networkShape=4,2&seed=0.42051&showTestData=false&discretize=false&percTrainData=50&x=true&y=true&xTimesY=false&xSquared=false&ySquared=false&cosX=false&sinX=false&cosY=false&sinY=false&collectStats=false&problem=classification&initZero=false&hideText=false)
