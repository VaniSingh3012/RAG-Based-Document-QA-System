# Transformer Architectures & Self-Attention Mechanisms
**Department of Artificial Intelligence | Advanced NLP Lecture Notes**

## 1. Overview and Evolution
Before 2017, sequence-to-sequence modeling relied heavily on Recurrent Neural Networks (RNNs), LSTMs, and GRUs. While effective, sequential recurrence prevented parallel computation across token sequences and struggled with long-range temporal dependencies due to vanishing gradients.
Vaswani et al. (2017) introduced the **Transformer architecture** in the seminal paper *"Attention Is All You Need"*, dispensing entirely with recurrence and convolutions in favor of self-attention.

## 2. Scaled Dot-Product Attention
The core computational primitive of the Transformer is Scaled Dot-Product Attention. Given input vectors transformed into Query ($Q$), Key ($K$), and Value ($V$) representations:

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right) V$$

Where:
- $Q \in \mathbb{R}^{n \times d_k}$ represents query vectors for sequence length $n$.
- $K \in \mathbb{R}^{m \times d_k}$ represents key vectors for sequence length $m$.
- $V \in \mathbb{R}^{m \times d_v}$ represents value vectors.
- $\sqrt{d_k}$ serves as the scaling factor preventing dot products from growing excessively large, which would push the softmax function into regions with vanishingly small gradients.

## 3. Multi-Head Attention (MHA)
Rather than computing a single attention distribution, Multi-Head Attention projects $Q, K, V$ into $h$ distinct lower-dimensional subspaces:
$$\text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \dots, \text{head}_h) W^O$$
Where $\text{head}_i = \text{Attention}(Q W_i^Q, K W_i^K, V W_i^V)$.
This empowers the network to simultaneously attend to information from different representation subspaces at different token positions (e.g., syntactic structure, semantic roles, and coreference).

## 4. Positional Encodings
Because self-attention operations are inherently permutation-invariant, Transformers inject sinusoidal or learned positional encodings into the input token embeddings:
$$PE_{(pos, 2i)} = \sin(pos / 10000^{2i/d_{\text{model}}})$$
$$PE_{(pos, 2i+1)} = \cos(pos / 10000^{2i/d_{\text{model}}})$$
