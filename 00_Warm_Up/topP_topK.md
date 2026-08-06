#### Temperature

Controls the creativity of the Model "How random the model's token selection is"

- **Lower temp**: good for deterministic response.
  - E.g (coding, summarization, & structured tasks).
- **Higher temp**: can lead to unexpected response.
  - E.g (brainstorming & creative writing).

**NOTE:** Temperature doesn't make the model smarter. It changes how much randomness is introduced during generation.

#### **Top-K VS Top-P?**

- **Top-K 'Top Items'**: These are the items/data that the model have seen.
- **Top-P 'Top Probabilities'**: Based on 'Top-K', for example (top-p = 0.7) means I want the 70% probability based on 'Top-K'

Best result? you should experiment the results by yourself
