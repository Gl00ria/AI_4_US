#### General Idea on how LLMs are trained

> **LARGE** Raw/Unlabeled Dataset -> Train -> Pretrained Model == Gen AI
>
> **LARGE** Raw/Unlabeled Dataset -> Train -> Pretrained Model -> Labeled Dataset -> Train == Fine-Tuned LLM
>
> Below image is from [LLMs-From Scratch](https://github.com/rasbt/LLMs-from-scratch)

## ![Model Training Cycle](../assets/model_training.png)

To Clear things up: For **Machine Learning Models**, data has to be labeled. _BUT,_ in case of LLMs? they are self-supervised. The model generates its own labels based on the input data.

### Stages of training LLMs

1. **Pre-Training:** Here you train the model on _unlabeled data_ and the final result is called '_Base Model OR Foundation Model_'
2. **Fine-Tuning:** Here you can farther train the _Foundation Model_ on a labeled data. **Fine-Tuning's** 2 most popular categories are:
   - **Instruction Fine-Tuning:** Where the labeled dataset consists of Instructions & Answer pairs.
   - **Classification Fine-Tuning:** Where the labeled dataset consists of txt & associated class labels. E.g., emails associated with "spam" & "not spam" labels.
