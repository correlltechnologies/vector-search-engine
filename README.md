# 📄 Vector-Space Search Engine (Python)

A simple **vector space search engine** implemented in Python, based on the tutorial by Ben E. C. Boyter.  
This project demonstrates how to index a collection of documents and perform **cosine similarity** search over them using a basic bag-of-words vector model.

Original tutorial:  
https://boyter.org/2010/08/build-vector-space-search-engine-python/

---

## 🚀 Overview

This project shows how to:

- Transform text documents into **concordances** (word frequency counts)
- Compare the similarity between a query and indexed documents using **cosine similarity**
- Rank documents by relevance based on similarity to a search term

This is a **learning-focused implementation**, intended to explain how search engines work at a fundamental level before introducing more advanced tools or frameworks.

---

## 📦 Features

- Tokenizes documents into word frequency vectors
- Computes vector magnitudes and cosine similarity
- Ranks documents based on relevance
- Uses only standard Python (no external dependencies)

---

## 🧠 How It Works

The search engine follows the **Vector Space Model**:

1. **Concordance Creation**  
   Each document is converted into a dictionary of word → frequency.

2. **Vector Magnitude**  
   The magnitude of each document vector is calculated using Euclidean length.

3. **Cosine Similarity**  
   Documents are ranked by comparing their vectors to the search query vector.

4. **Ranking**  
   Results are sorted by similarity score, highest first.

---
