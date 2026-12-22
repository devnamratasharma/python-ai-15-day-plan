import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# fake embeddings (real ones would come from an embedding API)
documents = {
    "Python is a programming language": [0.9, 0.1, 0.0],
    "JavaScript runs in the browser":   [0.8, 0.2, 0.1],
    "I love eating pizza":              [0.0, 0.1, 0.9],
    "Pasta is an Italian dish":         [0.1, 0.0, 0.8],
    "NumPy helps with maths in Python": [0.7, 0.3, 0.0],
}

def search(query_vector, top_k=3):
    texts = list(documents.keys())                 # the sentences
    vectors = np.array(list(documents.values()))     # the numbers
    scores = [cosine_similarity(query_vector, v) for v in vectors]
    best = np.argsort(scores)[::-1][:top_k]         # top k positions
    return [(texts[i], scores[i]) for i in best]

if __name__ == "__main__":
    query = np.array([0.85, 0.15, 0.0])   # pretend this is "coding languages"
    for text, score in search(query):
        print(f"{score:.2f}  {text}")