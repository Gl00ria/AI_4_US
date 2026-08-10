#### **Recurrent Neural Network (RNN):**

Processing a sequence of text and returning information from previous inputs which allows for context-aware prediction.

**Problem?** Struggles with long text inputs.

**NOTE:** this one is obsolete for LLMs.

---

#### **Long Short-Term Neural Network (LSTNN):**

Addresses the **RNN** limitations with a gate architecture (input, forget, output) that helps the model to retain/discard information selectively, which helps the model to manage long-term dependencies.

**Problem?** Poor for sequential logic.

**NOTE:** this one is obsolete for LLMs.

---

#### **Convolutional Neural Networks (CNN):**

Specialized neural networks designed for processing grid-like data (e.g., images, videos)

---

#### **[Transformers](https://github.com/Gl00ria/AI_4_US/blob/main/00_Warm_Up/00_Transformers.md):**

This one's used in modern **LLMs** like (GPT, Gemini), it handles the sequences without the overhead of **LSTNN**, which enhances the scalability & performance in processing large volumes of text.

**Transformers Pipeline**: The pipeline makes it easy to connect to a **Language Model**, give it input and receive output. [ Input --> Tokenize --> Model --> Post-processing --> Output ]

**NOTE:** this one is the core architecture for LLMs.
