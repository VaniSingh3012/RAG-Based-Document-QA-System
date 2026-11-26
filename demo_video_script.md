# Demo Video Script & Expo Presentation Guide
## Academic Question Answering System Using RAG (Project No. 72)
**HCLTech Career Shaper Programme | III Year Industry Project (2025–26)**  
**Student Name:** Vani Singh  
**College:** ABES Engineering College, Ghaziabad  
**Batch:** ABES_IAS26_LLM_Batch 04  

---

### ⏱️ Video Duration: Exactly 1 Minute 45 Seconds (Within 1–2 Minutes Limit)

#### 🎬 Scene 1: Introduction & Problem Context (0:00 – 0:25)
- **Visual on Screen:** Show the Streamlit Application homepage with the header: *"Academic Question Answering System Using RAG"* and student details badge.
- **Presenter Narration (Vani):**
  > "Hello everyone, my name is Vani Singh from ABES Engineering College, batch ABES_IAS26_LLM_Batch 04. Today, I am demonstrating my HCLTech III Year Industry Project: an Academic Question Answering System built using Retrieval-Augmented Generation (RAG).
  > In higher education, students and researchers spend countless hours manually searching through hundreds of pages of textbook PDFs, research papers, and lecture notes. While LLMs are powerful, they suffer from knowledge cutoffs and severe hallucinations. Our system bridges this gap by grounding answers in verified academic documents with transparent source citations."

---

#### 🎬 Scene 2: Document Ingestion & Corpus Indexing (0:25 – 0:45)
- **Visual on Screen:** Click on the **Document Ingestion** sidebar/file uploader. Highlight the loaded documents (TXT, PDF, Word, Markdown, HTML) and demonstrate the chunking counter (7 chunks / 4 docs).
- **Presenter Narration (Vani):**
  > "Our system features a multi-format document parser capable of ingesting PDF, Word, Markdown, HTML, and text files. Each document is segmented into overlapping semantic chunks of 250 words with a 40-word overlap, preserving conceptual continuity. These passages are indexed into a dense vector space using TF-IDF and Cosine Similarity, enabling sub-50 millisecond retrieval."

---

#### 🎬 Scene 3: Live Query Execution & Cognitive Routing (0:45 – 1:15)
- **Visual on Screen:** Click the sample query button *"What is Scaled Dot-Product Attention in Transformers?"* and press **Submit Query**.
- **Visual on Screen:** Point out the real-time badge:
  - Query Intent: `FACTUAL`
  - Retrieval Score: `0.7466`
  - Answer Quality: `0.816 / 1.0`
  - Latency: `0.042s`
  - Hallucination Guardrail: `PASS`
- **Presenter Narration (Vani):**
  > "Let's submit an academic query: *'What is Scaled Dot-Product Attention?'*. Notice how the built-in Query Classifier instantly identifies the inquiry as 'Factual'. 
  > The dense retriever pulls the top relevant passages, and the engine synthesizes a structured academic explanation. Crucially, the system attaches exact source chunk citations, such as `[CHK00002]`, and displays our RAGAS answer quality score. If a question is outside the corpus, our dual-stage hallucination guardrail refuses to generate an answer, ensuring 100% academic integrity."

---

#### 🎬 Scene 4: Benchmark EDA & Corpus Analytics (1:15 – 1:35)
- **Visual on Screen:** Switch to **Tab 2: Corpus Analytics & Benchmark EDA**. Show the KPI scorecards (500 passages, mean retrieval score 0.7466, mean answer quality 0.8029) and scroll through the generated visualisations (format distribution, query intents, retrieval vs quality scatter, correlation heatmap).
- **Presenter Narration (Vani):**
  > "Under the Benchmark EDA tab, we analyzed the 500-passage benchmark dataset provided by HCLTech. The results prove a strong positive correlation between retrieval precision and answer quality, achieving a mean retrieval similarity of 74.7% and a mean answer quality score of 80.3% across all cognitive query intents."

---

#### 🎬 Scene 5: Conclusion & Compliance (1:35 – 1:45)
- **Visual on Screen:** Switch to **Tab 4: Deliverables & Submission Status** showing the download buttons for the Project Synopsis, 11-page Project Report, cleaned dataset, and data dictionary.
- **Presenter Narration (Vani):**
  > "The project is fully documented in our 11-page technical report and complies with the DPDP Act 2023 with zero PII storage. All output deliverables are ready for evaluation. Thank you!"

---

### 🎙️ Quick Tips for Recording:
1. **Screen Recording Tool:** Use OBS Studio, Windows Game Bar (`Win + G`), or Loom.
2. **Audio:** Use a clean microphone or wired headset in a quiet room.
3. **Resolution:** 1080p full screen at 30 fps.
4. **App Launch Command:** `streamlit run app.py`
