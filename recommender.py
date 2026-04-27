import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# STEP 1: Load Data
df = pd.read_csv("cleaned_data.csv")

# STEP 2: Train-Test Split
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)

# STEP 3: Reduce Data Size
train_df = train_df.sample(n=50000, random_state=42)

# Keep top 1000 items
top_items = train_df['item_id'].value_counts().head(1000).index
train_df = train_df[train_df['item_id'].isin(top_items)]

# STEP 4: User-Item Matrix
user_item_matrix = train_df.pivot_table(
    index='user_id',
    columns='item_id',
    values='event',
    fill_value=0
)
print("Matrix created:", user_item_matrix.shape)

# STEP 5: Cosine Similarity (Manual)
matrix = user_item_matrix.values
dot_product = np.dot(matrix, matrix.T)
norms = np.linalg.norm(matrix, axis=1)
similarity = dot_product / (norms[:, None] * norms[None, :])
similarity = np.nan_to_num(similarity)
user_similarity_df = pd.DataFrame(
    similarity,
    index=user_item_matrix.index,
    columns=user_item_matrix.index
)

# STEP 6: Recommendation Function
def recommend(user_id, top_n=5):
    if user_id not in user_item_matrix.index:
        return []

    similar_users = user_similarity_df[user_id].sort_values(ascending=False)[1:6]

    recommended_items = {}

    for sim_user, score in similar_users.items():
        items = user_item_matrix.loc[sim_user]
        items = items[items > 0]

        for item in items.index:
            if item not in recommended_items:
                recommended_items[item] = 0
            recommended_items[item] += score

    user_items = user_item_matrix.loc[user_id]
    user_items = user_items[user_items > 0].index

    for item in user_items:
        recommended_items.pop(item, None)

    sorted_items = sorted(recommended_items.items(), key=lambda x: x[1], reverse=True)

    return [item for item, _ in sorted_items[:top_n]]

# STEP 7: Cold Start Handling
def recommend_safe(user_id, top_n=5):
    recs = recommend(user_id, top_n)

    if len(recs) == 0:
        popular_items = df.groupby('item_id')['event'].sum().sort_values(ascending=False)
        return list(popular_items.head(top_n).index)

    return recs

# STEP 8: Precision@K (Top 5 Recommendations)
def precision_at_k(user_id, k=5):
    recommended = recommend_safe(user_id, k)

    actual = test_df[test_df['user_id'] == user_id]['item_id'].values

    if len(actual) == 0:
        return 0

    relevant = len(set(recommended) & set(actual))
    return relevant / k

# STEP 9: Average Precision
def evaluate_precision(k=5, sample_users=50):
    users = list(user_item_matrix.index)
    users = users[:sample_users]

    scores = []

    for user in users:
        score = precision_at_k(user, k)
        scores.append(score)

    return sum(scores) / len(scores)

# STEP 10: Testing Block
if __name__ == "__main__":
    import random

    users = random.sample(list(user_item_matrix.index), 5)

    for user in users:
        print("User:", user)
        print("Recommendations:", recommend_safe(user))
        print("Precision@5:", precision_at_k(user))
        print()

    print("Average Precision@5:", evaluate_precision())