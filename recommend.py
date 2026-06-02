import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("Loading data...")

# Load data
df = pd.read_csv("data/amazon_products.csv", nrows=1000)

print("Preparing titles...")

df["title"] = df["title"].fillna("")

print("Creating TF-IDF vectors...")

vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["title"])

print("Calculating similarities...")

similarity_matrix = cosine_similarity(tfidf_matrix)

print("Similarity matrix ready!")


def recommend_product(product_index, top_n=5):

    similarity_scores = list(
        enumerate(similarity_matrix[product_index])
    )

    # Sort by similarity
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Skip itself and take top 50 similar products
    similarity_scores = similarity_scores[1:51]

    selected_category = df.iloc[product_index]["categoryName"]

    print("\nSelected Category:")
    print(selected_category)

    recommendations = []

    for idx, similarity in similarity_scores:

        # Only recommend products from same category
        if df.iloc[idx]["categoryName"] != selected_category:
            continue

        rating = df.iloc[idx]["stars"]
        reviews = df.iloc[idx]["reviews"]

        ranking_score = (
            similarity * 100
            + rating * 5
            + min(reviews / 5000, 5)
        )

        recommendations.append(
            (idx, similarity, ranking_score)
        )

    recommendations.sort(
        key=lambda x: x[2],
        reverse=True
    )

    print("\n" + "=" * 70)
    print("SELECTED PRODUCT")
    print("=" * 70)

    print(df.iloc[product_index]["title"])

    print("\n" + "=" * 70)
    print("TOP RECOMMENDATIONS")
    print("=" * 70)

    for idx, similarity, ranking_score in recommendations[:top_n]:

        print("\nProduct:")
        print(df.iloc[idx]["title"])

        print(f"Category: {df.iloc[idx]['categoryName']}")
        print(f"Similarity: {similarity:.3f}")
        print(f"Rating: {df.iloc[idx]['stars']}")
        print(f"Reviews: {df.iloc[idx]['reviews']}")
        print(f"Rank Score: {ranking_score:.2f}")

        print("-" * 70)


# ----------------------------
# SEARCH PRODUCT
# ----------------------------

search = input("Enter product name: ").lower()

matches = df[
    df["title"].str.lower().str.contains(search, na=False)
]

if len(matches) == 0:

    print("No matching products found.")

else:

    print("\nMatching Products:\n")

    matches = matches.head(10)

    for i, (_, row) in enumerate(matches.iterrows()):
        print(f"{i + 1}. {row['title']}")

    choice = int(input("\nChoose product number: "))

    selected_index = matches.index[choice - 1]

    recommend_product(selected_index)