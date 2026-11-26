"""
Academic Question Answering System Using RAG - Interactive Streamlit UI
HCLTech Career Shaper Programme | Project No. 72
Author: Vani Singh | ABES Engineering College (Batch 04)
"""

import os
import time
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from rag_engine import AcademicRAGSystem, QueryClassifier

# Page configuration
st.set_page_config(
    page_title="Academic RAG Q&A System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        padding: 24px;
        border-radius: 12px;
        color: white;
        margin-bottom: 25px;
    }
    .badge {
        background-color: rgba(255, 255, 255, 0.2);
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        margin-right: 8px;
        display: inline-block;
    }
    .metric-card {
        background: #f8f9fa;
        border-left: 5px solid #2a5298;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 12px;
    }
    .chunk-box {
        background: #f0f4f8;
        border: 1px solid #d0dbe5;
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'rag_system' not in st.session_state:
    st.session_state.rag_system = AcademicRAGSystem()
    # Ingest default sample academic docs
    sample_dir = os.path.join(os.path.dirname(__file__), "sample_documents")
    if os.path.exists(sample_dir):
        st.session_state.rag_system.ingest_directory(sample_dir)

if 'query_history' not in st.session_state:
    st.session_state.query_history = []

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/artificial-intelligence.png", width=70)
    st.title("Academic RAG Hub")
    st.markdown("**Project #72 | HCLTech**")
    st.markdown("🧑‍🎓 **Student:** Vani Singh")
    st.markdown("🆔 **Roll No:** 2300320120269")
    st.markdown("🏫 **College:** ABES Engineering College")
    st.markdown("🏷️ **Batch:** ABES_IAS26_LLM_Batch 04")
    st.markdown("---")
    
    st.subheader("📚 Corpus Status")
    doc_count = len(st.session_state.rag_system.indexed_docs)
    chunk_count = len(st.session_state.rag_system.all_chunks)
    st.metric("Documents Ingested", doc_count)
    st.metric("Indexed Chunks", chunk_count)
    
    st.markdown("---")
    st.subheader("⚙️ Retrieval Hyperparameters")
    top_k = st.slider("Top-K Passages", min_value=1, max_value=5, value=3)
    chunk_size = st.select_slider("Target Chunk Size (Words)", options=[150, 250, 350, 500], value=250)
    
    if st.button("🔄 Reload Sample Academic Corpus"):
        st.session_state.rag_system = AcademicRAGSystem()
        sample_dir = os.path.join(os.path.dirname(__file__), "sample_documents")
        st.session_state.rag_system.ingest_directory(sample_dir)
        st.success("Sample corpus reloaded!")
        st.rerun()

# Header Banner
st.markdown("""
<div class="main-header">
    <h1 style="margin:0; font-size: 2.2rem;">🎓 Academic Question Answering System Using RAG</h1>
    <p style="margin-top: 8px; font-size: 1.05rem; opacity: 0.9;">
        Enterprise-grade Retrieval-Augmented Generation for academic literature, research papers, and technical courseware.
    </p>
    <div style="margin-top: 12px;">
        <span class="badge">📘 Project No. 72</span>
        <span class="badge">🧠 LangChain & Vector DB</span>
        <span class="badge">🔍 Dense Cosine Retrieval</span>
        <span class="badge">🛡️ Hallucination Guardrails</span>
        <span class="badge">📊 RAGAS Evaluation</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Main Navigation Tabs
tab_qa, tab_eda, tab_dict, tab_files = st.tabs([
    "💬 Academic Q&A Assistant", 
    "📊 Corpus Analytics & Benchmark EDA", 
    "📑 Data Dictionary & Architecture", 
    "📥 Deliverables & Submission Status"
])

# ================= TAB 1: Q&A ASSISTANT =================
with tab_qa:
    col_upload, col_query = st.columns([1, 2])
    
    with col_upload:
        st.subheader("📄 Document Ingestion")
        st.markdown("Upload academic files (PDF, Word DOCX, TXT, MD, HTML):")
        uploaded_files = st.file_uploader(
            "Choose documents to add to the knowledge base", 
            type=['pdf', 'docx', 'txt', 'md', 'html'],
            accept_multiple_files=True
        )
        
        if uploaded_files:
            for uf in uploaded_files:
                save_dir = os.path.join(os.path.dirname(__file__), "data", "user_uploads")
                os.makedirs(save_dir, exist_ok=True)
                save_path = os.path.join(save_dir, uf.name)
                with open(save_path, "wb") as f:
                    f.write(uf.getbuffer())
                doc_meta = st.session_state.rag_system.ingest_document(save_path)
                st.success(f"Indexed: **{uf.name}** ({doc_meta['chunk_count']} chunks)")
            st.rerun()

        st.markdown("#### 📂 Currently Loaded Documents")
        if st.session_state.rag_system.indexed_docs:
            for d_id, d_info in st.session_state.rag_system.indexed_docs.items():
                st.markdown(f"- **{d_info['source_name']}** `[{d_info['doc_type']}]` — {d_info['chunk_count']} chunks ({d_info['total_words']} words)")
        else:
            st.info("No documents currently loaded.")

    with col_query:
        st.subheader("🔍 Ask an Academic Question")
        
        # Example queries
        st.markdown("**Sample Prompts:**")
        ex_cols = st.columns(3)
        sample_query = ""
        if ex_cols[0].button("💡 Attention Mechanism"):
            sample_query = "What is Scaled Dot-Product Attention in Transformers?"
        if ex_cols[1].button("⚖️ Compare RNN vs Transformer"):
            sample_query = "Compare RNNs and Transformers in natural language processing"
        if ex_cols[2].button("🛡️ RAG Architecture & Ethics"):
            sample_query = "How does RAG mitigate hallucinations and comply with DPDP Act 2023?"

        query_input = st.text_area(
            "Enter your technical or conceptual query:", 
            value=sample_query if sample_query else "",
            height=85,
            placeholder="e.g., Explain the backpropagation algorithm and gradient descent optimization."
        )
        
        col_btn, col_clear = st.columns([1, 4])
        ask_pressed = col_btn.button("🚀 Submit Query", type="primary")

        if ask_pressed and query_input.strip():
            with st.spinner("Retrieving relevant passages and synthesizing grounded answer..."):
                res = st.session_state.rag_system.ask(query_input.strip(), top_k=top_k)
                st.session_state.query_history.insert(0, res)

        # Display latest result
        if st.session_state.query_history:
            latest = st.session_state.query_history[0]
            st.markdown("---")
            
            # Metrics Row
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Query Intent", latest['query_type'].upper())
            m2.metric("Retrieval Score", f"{latest['retrieval_score']:.4f}")
            m3.metric("Answer Quality", f"{latest['quality_score']:.3f} / 1.0")
            m4.metric("Latency", f"{latest['latency_sec']}s")
            
            # Guardrail Status
            if latest['retrieval_score'] >= 0.70:
                st.success("✅ **Hallucination Guardrail: PASS** — High semantic grounding with corpus evidence.")
            elif latest['retrieval_score'] >= 0.55:
                st.info("ℹ️ **Hallucination Guardrail: MODERATE** — Moderate context alignment.")
            else:
                st.warning("⚠️ **Hallucination Guardrail: LOW CONFIDENCE** — Fallback triggered to prevent hallucination.")

            # Answer Content
            st.markdown(latest['answer'])
            
            # Retrieved Chunks Accordion
            with st.expander(f"📑 Inspect Retrieved Source Passages ({len(latest['retrieved_chunks'])} Chunks)"):
                for i, chunk in enumerate(latest['retrieved_chunks']):
                    st.markdown(f"""
                    <div class="chunk-box">
                        <b>Passage {i+1}:</b> <code>{chunk['chunk_id']}</code> | <b>Document:</b> {chunk['source_name']} (<code>{chunk['doc_type']}</code>) | <b>Score:</b> {chunk['retrieval_score']:.4f} | <b>Words:</b> {chunk['word_count']}
                        <p style="margin-top: 6px; font-size: 0.95rem; color: #333;">{chunk['chunk_text']}</p>
                    </div>
                    """, unsafe_allow_html=True)


# ================= TAB 2: BENCHMARK EDA =================
with tab_eda:
    st.subheader("📊 Corpus Benchmark Exploratory Data Analysis (EDA)")
    st.markdown("""
    This dashboard analyzes the **500-passage benchmark dataset** (`dataset.csv`) provided for the HCLTech RAG project, 
    measuring retrieval efficiency, query intent distributions, and generated answer quality.
    """)

    # Load dataset
    data_path = os.path.join(os.path.dirname(__file__), "dataset.csv")
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
        
        # Summary KPI Cards
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        kpi1.metric("Total Passages / Chunks", len(df))
        kpi2.metric("Mean Retrieval Score", f"{df['retrieval_score'].mean():.4f}")
        kpi3.metric("Mean Answer Quality", f"{df['answer_quality_score'].mean():.4f}")
        kpi4.metric("Avg Chunk Word Count", f"{df['word_count'].mean():.1f} words")
        
        st.markdown("---")
        
        # Plots Grid
        eda_dir = os.path.join(os.path.dirname(__file__), "eda_plots")
        pcol1, pcol2 = st.columns(2)
        
        if os.path.exists(os.path.join(eda_dir, "doc_type_distribution.png")):
            pcol1.image(os.path.join(eda_dir, "doc_type_distribution.png"), caption="Figure 1: Document Format Distribution", use_container_width=True)
            
        if os.path.exists(os.path.join(eda_dir, "query_type_distribution.png")):
            pcol2.image(os.path.join(eda_dir, "query_type_distribution.png"), caption="Figure 2: Query Intent Distribution", use_container_width=True)

        pcol3, pcol4 = st.columns(2)
        if os.path.exists(os.path.join(eda_dir, "retrieval_vs_quality_scatter.png")):
            pcol3.image(os.path.join(eda_dir, "retrieval_vs_quality_scatter.png"), caption="Figure 3: Retrieval Score vs Answer Quality", use_container_width=True)
            
        if os.path.exists(os.path.join(eda_dir, "correlation_heatmap.png")):
            pcol4.image(os.path.join(eda_dir, "correlation_heatmap.png"), caption="Figure 4: Correlation Matrix Heatmap", use_container_width=True)

        pcol5, pcol6 = st.columns(2)
        if os.path.exists(os.path.join(eda_dir, "quality_by_query_type_box.png")):
            pcol5.image(os.path.join(eda_dir, "quality_by_query_type_box.png"), caption="Figure 5: Answer Quality by Query Intent", use_container_width=True)
            
        if os.path.exists(os.path.join(eda_dir, "word_count_distribution.png")):
            pcol6.image(os.path.join(eda_dir, "word_count_distribution.png"), caption="Figure 6: Passage Chunk Word Count Distribution", use_container_width=True)

        st.markdown("---")
        st.subheader("🔍 Interactive Benchmark Data Explorer")
        st.dataframe(df, use_container_width=True)


# ================= TAB 3: DATA DICTIONARY & ARCHITECTURE =================
with tab_dict:
    st.subheader("📑 Data Dictionary (Schema Specification)")
    dict_path = os.path.join(os.path.dirname(__file__), "data_dictionary.csv")
    if os.path.exists(dict_path):
        dict_df = pd.read_csv(dict_path)
        st.dataframe(dict_df, use_container_width=True)
        
    st.markdown("---")
    st.subheader("🏗️ System Architecture & Workflow")
    st.markdown("""
    ```mermaid
    flowchart LR
        subgraph Ingestion["1. Document Ingestion"]
            A["Academic Documents<br/>(PDF, DOCX, TXT, MD, HTML)"] --> B["Document Parser"]
            B --> C["Recursive Chunker<br/>(250-400 words, 40 overlap)"]
        end

        subgraph Indexing["2. Vector Indexing"]
            C --> D["Embedding Engine / Vectorizer"]
            D --> E[("Vector Database<br/>TF-IDF & Dense Indices")]
        end

        subgraph Retrieval["3. Query & Retrieval"]
            F["Student / Researcher Query"] --> G["Query Intent Classifier"]
            F --> H["Dense Vector Retriever"]
            E --> H
            H --> I["Top-K Relevant Passages<br/>(Cosine Score >= 0.52)"]
        end

        subgraph Generation["4. Grounded Synthesis & Guardrails"]
            I --> J["Prompt Engineering Engine"]
            G --> J
            J --> K["LLM Synthesizer<br/>(Grounded Academic Generation)"]
            K --> L["Hallucination Filter<br/>& Source Attribution"]
            L --> M["Final Answer + Citations<br/>+ RAGAS Quality Metrics"]
        end
    ```
    """, unsafe_allow_html=True)

    st.markdown("""
    ### 🛡️ Ethical Considerations & DPDP Act 2023 Compliance
    - **No PII Storage**: Academic documents are stripped of personal identification before indexing.
    - **Hallucination Guardrail**: The system rejects generating answers when similarity scores fall below threshold `0.52`, citing insufficient context.
    - **Transparent Source Attribution**: Every response includes chunk identifiers `[CHK0000X]` allowing students to audit primary source passages.
    """)


# ================= TAB 4: DELIVERABLES & SUBMISSION =================
with tab_files:
    st.subheader("📦 Generated Project Deliverables for LMS Portal Submission")
    st.markdown("""
    Below are all deliverables required by the **HCLTech Career Shaper Programme (Project No. 72)**, 
    ready for upload to the **Career Shaper LMS portal** shown in your submission screenshot:
    """)
    
    deliv_cols = st.columns(2)
    
    with deliv_cols[0]:
        st.markdown("### 📄 Reports & Synopsis")
        
        # Project Synopsis
        synopsis_path = os.path.join(os.path.dirname(__file__), "Project_Synopsis_Vani_Singh.docx")
        if os.path.exists(synopsis_path):
            with open(synopsis_path, "rb") as f:
                st.download_button(
                    "📥 Download Project_Synopsis_Vani_Singh.docx",
                    data=f.read(),
                    file_name="Project_Synopsis_Vani_Singh.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
        
        # Project Report DOCX
        report_docx_path = os.path.join(os.path.dirname(__file__), "Project_Report.docx")
        if os.path.exists(report_docx_path):
            with open(report_docx_path, "rb") as f:
                st.download_button(
                    "📥 Download Project_Report.docx (Full 8+ Page Report)",
                    data=f.read(),
                    file_name="Project_Report.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )

        # Project Report PDF
        report_pdf_path = os.path.join(os.path.dirname(__file__), "Project_Report.pdf")
        if os.path.exists(report_pdf_path):
            with open(report_pdf_path, "rb") as f:
                st.download_button(
                    "📥 Download Project_Report.pdf (Formatted 8+ Page PDF)",
                    data=f.read(),
                    file_name="Project_Report.pdf",
                    mime="application/pdf"
                )

    with deliv_cols[1]:
        st.markdown("### 📊 Datasets & Code Deliverables")
        
        # dataset.csv
        dset_path = os.path.join(os.path.dirname(__file__), "dataset.csv")
        if os.path.exists(dset_path):
            with open(dset_path, "rb") as f:
                st.download_button(
                    "📥 Download dataset.csv (500 Rows Benchmark)",
                    data=f.read(),
                    file_name="dataset.csv",
                    mime="text/csv"
                )

        # dataset_cleaned.csv
        dset_c_path = os.path.join(os.path.dirname(__file__), "dataset_cleaned.csv")
        if os.path.exists(dset_c_path):
            with open(dset_c_path, "rb") as f:
                st.download_button(
                    "📥 Download dataset_cleaned.csv (Enriched & Categorized)",
                    data=f.read(),
                    file_name="dataset_cleaned.csv",
                    mime="text/csv"
                )

        # data_dictionary.csv
        dict_path = os.path.join(os.path.dirname(__file__), "data_dictionary.csv")
        if os.path.exists(dict_path):
            with open(dict_path, "rb") as f:
                st.download_button(
                    "📥 Download data_dictionary.csv (All Columns Described)",
                    data=f.read(),
                    file_name="data_dictionary.csv",
                    mime="text/csv"
                )

        # EDA Notebook
        nb_path = os.path.join(os.path.dirname(__file__), "EDA_Notebook.ipynb")
        if os.path.exists(nb_path):
            with open(nb_path, "rb") as f:
                st.download_button(
                    "📥 Download EDA_Notebook.ipynb (Interactive Jupyter Notebook)",
                    data=f.read(),
                    file_name="EDA_Notebook.ipynb",
                    mime="application/x-ipynb+json"
                )

    st.markdown("---")
    st.subheader("🎥 Demo Video Narration & Expo Script")
    script_path = os.path.join(os.path.dirname(__file__), "demo_video_script.md")
    if os.path.exists(script_path):
        with open(script_path, "r", encoding="utf-8") as f:
            st.markdown(f.read())
