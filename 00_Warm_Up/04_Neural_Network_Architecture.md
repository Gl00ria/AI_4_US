> [!tip] Starting From Simplest
>
> These architectures aren't necessarily successive versions of one another. They solve different problems!

1. **Feed Forward Network (FFN):**
   - **DESC:** Data goes from one side, passes through layers of artificial neurons, and comes out the other. Each neuron takes numbers in, multiplies them by weights, combines them, and passes the result forward.
   - **MECHANISM:** The network adjusts those weights during training until its predictions improve.
   - **WEAKNESS:** It doesn't inherently understand relationships between input positions or sequential dependencies. It processes the input as a fixed-size collection of values.

2. **Convolutional Neural Network (CNN):**
   - **DESC:** Data passes through filters **(kernels)** that scan small portions of the input, looking for patterns such as edges, shapes, and textures.
   - **MECHANISM:**
     - Early layers detect simple patterns.
     - Deeper layers combine them into more complex patterns.
   - **STRENGTH:** Excellent at recognizing spatial patterns, particularly in images.
   - **WEAKNESS:** Traditional CNNs aren't naturally designed to capture long-range relationships or sequential dependencies.
   - **Example:** Recognizing a cat in a photograph.

3. **Recurrent Neural Network (RNN):**
   - **DESC:** Processes sequential data one element at a time while retaining information from previous inputs, allowing context-aware predictions.
   - **MECHANISM:** Each new input is processed using both the current input and information retained from previous inputs through a hidden state (memory).
   - **STRENGTH:** Designed to handle sequential data where previous information matters.
   - **WEAKNESS:**
     - Struggles to retain information over long sequences.
     - Difficult to parallelize during training.
   - **Example:** Processing a sentence word by word while retaining information about previously read words.

   - **RNN Types:**
     - **LSTM (Long Short-Term Memory):**
       Uses three gates (input, forget, output) to selectively retain, update, or discard information. Helps capture long-term dependencies and reduces the vanishing gradient problem.
     - **GRU (Gated Recurrent Unit):**
       A simpler alternative to LSTM that uses two gates (reset and update) to control information flow. Has fewer parameters and can be computationally more efficient.

   > [!note] RNNs and LLMs
   > LSTMs and GRUs have largely been superseded by Transformers in modern mainstream LLMs, but remain useful in other sequential-data applications.

4. **Transformer:**
   - **DESC:** Processes relationships between elements in a sequence using a mechanism called **Attention**. Unlike traditional RNNs, Transformers can process sequence elements in parallel during training.
   - **MECHANISM:** Attention allows the network to determine which other words or tokens are important when processing a particular token.
   - **STRENGTH:** Excellent at capturing long-range relationships and handling language, code, and other sequential data.
   - **WEAKNESS:** Can require substantial computing power and memory, particularly when processing long sequences.
   - **Example:** When processing "The animal didn't cross the street because it was tired", attention helps the model associate "it" with "animal".

   > [!note]
   >
   > - **NOTE1:** This is the core architecture behind modern LLMs.

5. **Diffusion:**
   - **DESC:** A generative modeling approach that learns to generate data by gradually removing noise. During training, noise is progressively added to existing data (such as images). The model learns how to reverse this process and remove the noise.
   - **MECHANISM:** During generation, it starts with random noise and repeatedly de-noises it until meaningful data emerges.
   - **STRENGTH:** Excellent at generating realistic images, audio, and other types of data.
   - **WEAKNESS:** Generation can require many de-noising steps, making it computationally expensive or relatively slow.
   - **Example:** Generating an image from a text prompt.

> [!note] Important Distinction
> Transformers can also be used inside diffusion models. These categories aren't mutually exclusive.
