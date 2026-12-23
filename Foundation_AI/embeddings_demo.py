
# TODO1: pip install sentence-transformers
from sentence_transformers import SentenceTransformer

# Load a pretrained embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

sentences = [
    "I love artificial intelligence",
    "AI is fascinating",
    "I enjoy playing cricket"
]

# Generate embeddings
embeddings = model.encode(sentences)

print("Embedding shape:", embeddings.shape)

# Display first sentence's embedding
print("\nFirst embedding:")
print(embeddings[0])

# Compare sentence embeddings
similarities = model.similarity(embeddings, embeddings)

print("\nSimilarity matrix:")
print(similarities)

#TODO3: python embeddings_demo.py