# AI-Powered Product Recommendation System

## Overview

This project is a content-based product recommendation system built using Amazon product data. It recommends similar products by analyzing product titles using TF-IDF vectorization and cosine similarity, while also considering ratings and review counts for better ranking.

## Features

- Product search functionality
- Content-based recommendations
- TF-IDF text vectorization
- Cosine similarity matching
- Rating and review-based ranking
- Category-aware recommendations

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn

## Dataset

⚠️ **The dataset is not included in this repository because the file size exceeds GitHub's upload limits.**

You can download the dataset from the link below:

**Dataset Download:**

[https://drive.google.com/file/d/1iNbgsrRIWYUnDiWrkRcuD130jIZJts1L/view?usp=sharing](https://drive.google.com/file/d/1iNbgsrRIWYUnDiWrkRcuD130jIZJts1L/view?usp=sharing)

After downloading, place the CSV file inside a folder named `data` in the project root:

```text
amazon-product-recommender/
│
├── data/
│   └── amazon_products.csv
├── recommend.py
├── requirements.txt
└── README.md
```

## How It Works

1. Product titles are converted into numerical vectors using TF-IDF.
2. Cosine similarity is calculated between products.
3. Similar products from the same category are identified.
4. Recommendations are ranked using:
   - Similarity score
   - Product rating
   - Review count

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python recommend.py
```

## Example Usage

1. Enter a product name.
2. Select a matching product from the search results.
3. View the top recommended products with their ratings and reviews.

## Future Improvements

- Web interface using Streamlit
- Personalized user recommendations
- Image-based product similarity
- Integration with live product data

## Author

**Sriya E**
