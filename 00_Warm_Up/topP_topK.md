#### Temperature Control (Top-K & Top-P) aka _(Nucleus Sampling)_

Used to control the degree of randomness in token selection.

- **Lower temp**: good for deterministic response.
- **Higher temp**: can lead to unexpected response.

**Top-K VS Top-P?**

- **Top-K 'Top Items'**: These are the items/data that the model have seen.
- **Top-P 'Top Probabilities'**: Based on 'Top-K', for example (top-p = 0.7) means I want the 70% probability based on 'Top-K'

Best result? you should experiment the results by yourself
