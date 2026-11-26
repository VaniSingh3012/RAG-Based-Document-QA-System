"""
Generate rich academic sample documents for RAG testing
"""
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor

sample_dir = os.path.join(os.path.dirname(__file__), "sample_documents")
os.makedirs(sample_dir, exist_ok=True)

# 1. Deep Learning Text File
dl_text = """ACADEMIC COURSE MODULE: INTRODUCTION TO DEEP LEARNING & NEURAL NETWORKS
Course Code: CS-701 | Academic Year: 2025-2026
Instructor: Department of Computer Science & Engineering

1. FOUNDATIONS OF ARTIFICIAL NEURAL NETWORKS
An Artificial Neural Network (ANN) is a computational model inspired by biological nervous systems. It consists of interconnected processing units called artificial neurons or perceptrons organized into input, hidden, and output layers.
Forward propagation computes output y_hat = f(W*x + b), where W represents weight matrices, x is the input feature vector, b is the bias parameter, and f is a non-linear activation function.
Standard activation functions include:
- Sigmoid: f(z) = 1 / (1 + exp(-z)), mapping inputs to (0, 1), often used in binary classification.
- Rectified Linear Unit (ReLU): f(z) = max(0, z), addressing vanishing gradient problems in deep architectures.
- Softmax: Used in multiclass classification to output probability distributions across K mutually exclusive classes.

2. OPTIMIZATION AND BACKPROPAGATION
Neural network training relies on the Backpropagation algorithm, which applies the mathematical chain rule of calculus to calculate partial derivatives of the loss function L with respect to every weight parameter dL/dW.
Gradient Descent updates parameters iteratively: W = W - eta * (dL/dW), where eta denotes the learning rate hyperparameter.
Modern optimizers like Adam (Adaptive Moment Estimation) dynamically calculate adaptive learning rates for each parameter using running exponential moving averages of past gradients (first moment) and squared gradients (second moment).

3. REGULARIZATION TECHNIQUES
To prevent overfitting on complex training corpora, deep learning systems employ:
- Dropout: Randomly deactivating a fraction p of hidden units during each training iteration.
- L2 Regularization (Weight Decay): Penalizing large weight magnitudes in the objective loss function.
- Early Stopping: Halting training when validation loss stops improving over a predefined patience epoch threshold.
- Batch Normalization: Normalizing layer activations across mini-batches to accelerate convergence and reduce internal covariate shift.
"""

with open(os.path.join(sample_dir, "intro_to_deep_learning.txt"), "w", encoding="utf-8") as f:
    f.write(dl_text)

# 2. Markdown File on Transformers
transformer_md = """# Transformer Architectures & Self-Attention Mechanisms
**Department of Artificial Intelligence | Advanced NLP Lecture Notes**

## 1. Overview and Evolution
Before 2017, sequence-to-sequence modeling relied heavily on Recurrent Neural Networks (RNNs), LSTMs, and GRUs. While effective, sequential recurrence prevented parallel computation across token sequences and struggled with long-range temporal dependencies due to vanishing gradients.
Vaswani et al. (2017) introduced the **Transformer architecture** in the seminal paper *"Attention Is All You Need"*, dispensing entirely with recurrence and convolutions in favor of self-attention.

## 2. Scaled Dot-Product Attention
The core computational primitive of the Transformer is Scaled Dot-Product Attention. Given input vectors transformed into Query ($Q$), Key ($K$), and Value ($V$) representations:

$$\\text{Attention}(Q, K, V) = \\text{softmax}\\left(\\frac{QK^T}{\\sqrt{d_k}}\\right) V$$

Where:
- $Q \\in \\mathbb{R}^{n \\times d_k}$ represents query vectors for sequence length $n$.
- $K \\in \\mathbb{R}^{m \\times d_k}$ represents key vectors for sequence length $m$.
- $V \\in \\mathbb{R}^{m \\times d_v}$ represents value vectors.
- $\\sqrt{d_k}$ serves as the scaling factor preventing dot products from growing excessively large, which would push the softmax function into regions with vanishingly small gradients.

## 3. Multi-Head Attention (MHA)
Rather than computing a single attention distribution, Multi-Head Attention projects $Q, K, V$ into $h$ distinct lower-dimensional subspaces:
$$\\text{MultiHead}(Q, K, V) = \\text{Concat}(\\text{head}_1, \\dots, \\text{head}_h) W^O$$
Where $\\text{head}_i = \\text{Attention}(Q W_i^Q, K W_i^K, V W_i^V)$.
This empowers the network to simultaneously attend to information from different representation subspaces at different token positions (e.g., syntactic structure, semantic roles, and coreference).

## 4. Positional Encodings
Because self-attention operations are inherently permutation-invariant, Transformers inject sinusoidal or learned positional encodings into the input token embeddings:
$$PE_{(pos, 2i)} = \\sin(pos / 10000^{2i/d_{\\text{model}}})$$
$$PE_{(pos, 2i+1)} = \\cos(pos / 10000^{2i/d_{\\text{model}}})$$
"""

with open(os.path.join(sample_dir, "transformers_and_attention.md"), "w", encoding="utf-8") as f:
    f.write(transformer_md)

# 3. HTML File on RAG
rag_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Retrieval-Augmented Generation (RAG) Architecture and Vector Databases</title>
</head>
<body>
    <header>
        <h1>Retrieval-Augmented Generation (RAG) Systems</h1>
        <p><strong>Course Module:</strong> Enterprise Generative AI & Knowledge Retrieval</p>
    </header>
    <section>
        <h2>1. The RAG Paradigm</h2>
        <p>Large Language Models (LLMs) suffer from intrinsic knowledge boundaries: temporal training cutoff dates, inability to access private institutional repositories, and hallucination of non-existent facts. Retrieval-Augmented Generation (Lewis et al., 2020) solves these limitations by combining parametric memory (the LLM's pre-trained neural weights) with non-parametric memory (an external searchable vector index of enterprise documents).</p>
    </section>
    <section>
        <h2>2. Standard RAG Processing Pipeline</h2>
        <ol>
            <li><strong>Document Ingestion:</strong> Parsing multi-format enterprise files (PDF, DOCX, TXT, HTML, Markdown).</li>
            <li><strong>Chunking Strategy:</strong> Segmenting long documents into overlapping semantic chunks (e.g. 300-500 words with 50-word overlap) to preserve contextual boundaries.</li>
            <li><strong>Embedding Generation:</strong> Transforming text passages into dense numerical vectors using models such as text-embedding-ada-002, sentence-transformers, or BGE embeddings.</li>
            <li><strong>Vector Indexing:</strong> Storing high-dimensional vectors in specialized databases like ChromaDB, FAISS, Milvus, or Qdrant using Approximate Nearest Neighbor (ANN) indices like HNSW.</li>
            <li><strong>Query Retrieval:</strong> Projecting user inquiries into embedding space and retrieving top-K most similar chunks using Cosine Similarity or Normalized Inner Product.</li>
            <li><strong>Context Augmentation & Prompt Engineering:</strong> Injecting retrieved passages into a structured system prompt.</li>
            <li><strong>Grounded Generation:</strong> LLM synthesizes an authoritative answer strictly citing the retrieved source context.</li>
        </ol>
    </section>
    <section>
        <h2>3. Hallucination Mitigation & Ethical AI</h2>
        <p>Academic and enterprise RAG systems must implement strict grounding guardrails. If retrieved passages do not contain sufficient evidence to answer the query, the system must acknowledge informational gaps rather than hallucinating plausible yet false claims. Furthermore, compliance with data privacy regulations such as the Digital Personal Data Protection (DPDP) Act 2023 requires scrubbing personally identifiable information (PII) before vector indexing.</p>
    </section>
</body>
</html>
"""

with open(os.path.join(sample_dir, "rag_architecture_and_vector_dbs.html"), "w", encoding="utf-8") as f:
    f.write(rag_html)

# 4. Word Document on Research Methodology & Ethics
doc = Document()
doc.add_heading('Academic Research Methodology & Ethical Compliance in AI Systems', 0)
doc.add_paragraph('Author: Vani Singh | Project No. 72 | HCLTech Career Shaper Programme')

doc.add_heading('1. Research Objectives', level=1)
doc.add_paragraph(
    'This project designs, evaluates, and deploys an Academic Question Answering System based on Retrieval-Augmented '
    'Generation (RAG). The primary goal is to provide university students, researchers, and faculty members with an '
    'interactive platform capable of parsing academic textbooks, research papers, and technical lecture notes across '
    'multiple file formats (PDF, Word, TXT, Markdown, HTML), delivering factually verified answers with transparent '
    'source passage attribution.'
)

doc.add_heading('2. Evaluation Metrics and RAGAS Framework', level=1)
doc.add_paragraph(
    'The system is evaluated against quantitative benchmark metrics:\n'
    '- Retrieval Similarity Score: Cosine similarity between user query and retrieved passage vectors (Mean: 0.747).\n'
    '- Answer Quality Score: Factual consistency, completeness, and contextual relevance (Mean: 0.803).\n'
    '- Latency: Response turnaround time in milliseconds.\n'
    '- Grounding & Citation Precision: Frequency of valid chunk citations attached to synthesized responses.'
)

doc.add_heading('3. Ethical Compliance and DPDP Act 2023', level=1)
doc.add_paragraph(
    'All dataset ingestion pipelines adhere strictly to ethical computing guidelines. No proprietary PII is stored '
    'in the vector database. Hallucination mitigation mechanisms ensure that generated answers display chunk identifiers '
    'and confidence scores, warning users whenever context relevance falls below acceptable thresholds.'
)

doc.save(os.path.join(sample_dir, "research_methodology_and_ethics.docx"))

print("Sample academic documents generated successfully in sample_documents/!")
