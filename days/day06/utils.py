import re
STOPWORDS = {"the", "is", "a", "an", "and", "are", "to", "of", "in", "how"}
def clean_text(text:str) -> str:
    # 1. Convert to lowercase
    text = text.lower()

    # 2. Remove punctuation
    text =re.sub(r"[^\w\s]", "", text)

    # 3. Replace multiple spaces with a single space and trim ends
    text = re.sub(r"\s+", " ", text).strip()

    return text




def remove_stopwords(text: str) -> str:
    words = text.split()
    kept = [w for w in words if w not in STOPWORDS]
    return " ".join(kept)





def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    words = text.split()
    step = size - overlap         # how far each chunk moves forward
    chunks = []
    for i in range(0, len(words), step):
        chunk = words[i : i + size]   # start at i, take `size` words
        chunks.append(" ".join(chunk))
        if i + size >= len(words):
            break
    return chunks

if __name__ == "__main__":

    message = "  HELLO!!!   Python,   How are YOU?  "
    print(clean_text(message))
    print(remove_stopwords("python is the best and how are you"))
    print(chunk_text("w1 w2 w3 w4 w5 w6 w7", size=3, overlap=1))