"""
EDA & Data Cleaning Script for Academic Question Answering System Using RAG
Project No. 72 - HCLTech Career Shaper Programme
Author: Vani Singh | ABES Engineering College (Batch 04)
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 13
plt.rcParams['axes.labelsize'] = 11

def run_eda(data_path="dataset.csv", output_dir="eda_plots"):
    os.makedirs(output_dir, exist_ok=True)
    print(f"[*] Loading dataset from: {data_path}")
    df = pd.read_csv(data_path)
    
    print("\n--- 1. DATASET OVERVIEW ---")
    print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"Columns: {list(df.columns)}")
    print("\nMissing values:\n", df.isnull().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    
    print("\n--- 2. DESCRIPTIVE STATISTICS ---")
    desc = df.describe().T
    print(desc)
    
    # 3. Clean & Preprocess
    df_cleaned = df.copy()
    # Ensure types
    df_cleaned['doc_id'] = df_cleaned['doc_id'].astype(str).str.strip()
    df_cleaned['doc_type'] = df_cleaned['doc_type'].astype(str).str.strip()
    df_cleaned['chunk_id'] = df_cleaned['chunk_id'].astype(str).str.strip()
    df_cleaned['query_type'] = df_cleaned['query_type'].astype(str).str.strip()
    df_cleaned['word_count'] = pd.to_numeric(df_cleaned['word_count'], errors='coerce')
    df_cleaned['retrieval_score'] = pd.to_numeric(df_cleaned['retrieval_score'], errors='coerce')
    df_cleaned['answer_quality_score'] = pd.to_numeric(df_cleaned['answer_quality_score'], errors='coerce')
    
    # Feature Engineering
    # Quality Tier: Low (<0.70), Medium (0.70 - 0.85), High (>0.85)
    df_cleaned['quality_tier'] = pd.cut(
        df_cleaned['answer_quality_score'],
        bins=[0.0, 0.70, 0.85, 1.0],
        labels=['Needs Refinement (<0.70)', 'Good (0.70-0.85)', 'Excellent (>0.85)']
    )
    # Retrieval Tier: Low (<0.65), Medium (0.65 - 0.80), High (>0.80)
    df_cleaned['retrieval_tier'] = pd.cut(
        df_cleaned['retrieval_score'],
        bins=[0.0, 0.65, 0.80, 1.0],
        labels=['Low Match (<0.65)', 'Moderate Match (0.65-0.80)', 'High Match (>0.80)']
    )
    # RAG Efficiency Index = retrieval_score * answer_quality_score
    df_cleaned['rag_efficiency_index'] = (df_cleaned['retrieval_score'] * df_cleaned['answer_quality_score']).round(4)
    
    cleaned_path = "dataset_cleaned.csv"
    df_cleaned.to_csv(cleaned_path, index=False)
    df_cleaned.to_csv(os.path.join("data", "dataset_cleaned.csv"), index=False)
    print(f"\n[+] Cleaned and feature-engineered dataset saved to {cleaned_path}")
    
    palette = sns.color_palette("mako")
    
    # Visualisation 1: Document Type Distribution & Avg Quality
    plt.figure(figsize=(10, 5))
    ax = sns.countplot(data=df, x='doc_type', order=df['doc_type'].value_counts().index, palette='viridis')
    plt.title("Figure 1: Distribution of Academic Document Formats (Corpus Diversity)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Document Format", fontweight='semibold')
    plt.ylabel("Passage / Chunk Count", fontweight='semibold')
    for p in ax.patches:
        ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', xytext=(0, 5), textcoords='offset points', fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "doc_type_distribution.png"), dpi=300)
    plt.close()
    
    # Visualisation 2: Query Type Distribution
    plt.figure(figsize=(10, 5))
    ax2 = sns.countplot(data=df, x='query_type', order=df['query_type'].value_counts().index, palette='crest')
    plt.title("Figure 2: Academic Query Intent Categories in Benchmark", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Query Type / Cognitive Depth", fontweight='semibold')
    plt.ylabel("Query Frequency", fontweight='semibold')
    for p in ax2.patches:
        ax2.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', xytext=(0, 5), textcoords='offset points', fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "query_type_distribution.png"), dpi=300)
    plt.close()

    # Visualisation 3: Word Count Distribution across Chunks
    plt.figure(figsize=(10, 5))
    sns.histplot(df['word_count'], bins=25, kde=True, color='#2E86AB', edgecolor='white')
    mean_wc = df['word_count'].mean()
    median_wc = df['word_count'].median()
    plt.axvline(mean_wc, color='red', linestyle='--', label=f'Mean Word Count: {mean_wc:.1f}')
    plt.axvline(median_wc, color='green', linestyle=':', label=f'Median Word Count: {median_wc:.1f}')
    plt.title("Figure 3: Chunk Word Count Distribution (Recursive Text Splitter)", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Word Count per Chunk", fontweight='semibold')
    plt.ylabel("Chunk Frequency", fontweight='semibold')
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "word_count_distribution.png"), dpi=300)
    plt.close()

    # Visualisation 4: Retrieval Score vs Answer Quality Score Scatter Plot
    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        data=df,
        x='retrieval_score',
        y='answer_quality_score',
        hue='query_type',
        style='query_type',
        s=60,
        alpha=0.85,
        palette='tab10'
    )
    # Regression trend line
    sns.regplot(data=df, x='retrieval_score', y='answer_quality_score', scatter=False, color='black', line_kws={'linestyle':'--','linewidth':2, 'label':'Linear Trendline'})
    plt.title("Figure 4: Dense Retrieval Score vs RAG Answer Quality Score", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Retrieval Similarity Score (Cosine / Dot-Product)", fontweight='semibold')
    plt.ylabel("Generated Answer Quality Score (RAGAS)", fontweight='semibold')
    plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "retrieval_vs_quality_scatter.png"), dpi=300)
    plt.close()

    # Visualisation 5: Correlation Heatmap
    plt.figure(figsize=(8, 6))
    numeric_df = df[['word_count', 'retrieval_score', 'answer_quality_score']]
    corr = numeric_df.corr()
    sns.heatmap(corr, annot=True, cmap='Blues', fmt=".3f", linewidths=1.5, cbar=True, square=True)
    plt.title("Figure 5: Pearson Correlation Matrix of RAG Pipeline Metrics", fontsize=13, fontweight='bold', pad=12)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "correlation_heatmap.png"), dpi=300)
    plt.close()

    # Visualisation 6: Answer Quality by Query Type Box Plot
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='query_type', y='answer_quality_score', palette='Set2')
    sns.stripplot(data=df, x='query_type', y='answer_quality_score', color='black', alpha=0.3, jitter=0.2, size=4)
    plt.title("Figure 6: Answer Quality Distribution Across Query Intents", fontsize=13, fontweight='bold', pad=12)
    plt.xlabel("Academic Query Intent", fontweight='semibold')
    plt.ylabel("Answer Quality Score", fontweight='semibold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "quality_by_query_type_box.png"), dpi=300)
    plt.close()

    # Visualisation 7: Quality Tier Pie Chart
    plt.figure(figsize=(8, 6))
    quality_counts = df_cleaned['quality_tier'].value_counts()
    colors = ['#2ca02c', '#1f77b4', '#ff7f0e']
    plt.pie(quality_counts, labels=quality_counts.index, autopct='%1.1f%%', startangle=140, colors=colors, explode=[0.05, 0.02, 0.02])
    plt.title("Figure 7: Overall RAG Answer Quality Tiers (N=500)", fontsize=13, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "quality_tier_pie.png"), dpi=300)
    plt.close()

    print(f"\n[+] Successfully generated 7 publication-quality visualisations in '{output_dir}/'")
    return df, df_cleaned

if __name__ == "__main__":
    run_eda()
