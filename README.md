📄 Vector-Space Search Engine (Python)

A simple vector space search engine implemented in Python, based on the tutorial by Ben E. C. Boyter.
This project demonstrates how to index a collection of documents and perform cosine similarity search over them using a basic bag-of-words vector model. 
Boyter

🚀 Overview

This project shows how to:

Transform text documents into concordances (word frequency counts). 
Boyter

Compare the similarity between a query and indexed documents using cosine similarity in a vector space. 
Boyter

Rank documents by relevance based on similarity to a search term. 
Boyter

This is a learning implementation, ideal for understanding fundamentals of search before using more advanced or scalable solutions.

📦 Features

✔ Tokenizes documents and builds term count vectors
✔ Computes vector magnitudes and cosine similarity
✔ Ranks and displays documents that match a query
✔ Works entirely with standard Python (no external ML libraries)

🧠 How It Works

The engine follows these core concepts:

Concordance creation – Counts occurrences of each word in a document. 
Boyter

Vector comparison – Uses cosine similarity to compute how closely a query matches a document. 
Boyter

Ranking – Documents with higher similarity scores display first.

This approach is a basic example of the vector space model used in information retrieval. 
Boyter

📁 Repository Structure
.
├── main.py            # Core search engine script
├── docs/              # Optional folder for sample documents
├── tests/             # Unit tests (optional)
├── .gitignore
└── README.md

🛠 Requirements

Python 3.7+ (or higher)

No additional dependencies required

▶️ Usage

Clone the repository:

git clone https://github.com/<your-username>/vector-space-search.git
cd vector-space-search


Run the search script:

python main.py


Enter a search query when prompted:

Enter Search Term:


The program returns top matches with scores and snippets of their content.

📌 Example Output
Enter Search Term: captcha

0.1240 Why You Shouldnt roll your own CAPTCHA…
0.0957 Why CAPTCHA Never Use Numbers…
