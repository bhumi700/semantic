"""
FAISS vector index.
Kept in memory because product count is small (20–100).
"""

import faiss
import numpy as np

VECTOR_SIZE = 384

faiss_index = faiss.IndexFlatL2(VECTOR_SIZE)

# This list keeps track of which vector belongs to which product
stored_product_ids = []

def add_product_vector(vector, product_id):
    vector_np = np.array([vector]).astype("float32")
    faiss_index.add(vector_np)
    stored_product_ids.append(product_id)

def search_similar_products(query_vector, top_k=5):
    query_np = np.array([query_vector]).astype("float32")
    distances, indexes = faiss_index.search(query_np, top_k)

    results = []
    for idx in indexes[0]:
        if idx < len(stored_product_ids):
            results.append(stored_product_ids[idx])

    return results

