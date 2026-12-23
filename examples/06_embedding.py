"""06 Embedding：生成文本向量并计算相似度。

使用 ``text-embedding-3-small`` 生成向量，通过余弦相似度比较两段文本的
语义相近程度。可作为检索、聚类、推荐等场景的基础。

运行：
    python examples/06_embedding.py
"""

import math
import os

from helpers.client import get_client

EMBEDDING_MODEL = os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


def main() -> None:
    client = get_client()

    texts = [
        "今天天气很好，适合出门散步。",
        "晴空万里，正是郊游的好时候。",
        "人工智能正在改变软件开发的方式。",
    ]

    response = client.embeddings.create(model=EMBEDDING_MODEL, input=texts)
    embeddings = [item.embedding for item in response.data]

    for i, text in enumerate(texts):
        print(f"[{i}] {text}")

    print("\n两两余弦相似度：")
    for i in range(len(embeddings)):
        for j in range(i + 1, len(embeddings)):
            score = cosine_similarity(embeddings[i], embeddings[j])
            print(f"  {i} vs {j}: {score:.4f}")


if __name__ == "__main__":
    main()
