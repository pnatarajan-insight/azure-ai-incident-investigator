from pathlib import Path


KNOWLEDGE_DIR = Path("knowledge")


def load_knowledge_articles():

    articles = []

    for file_path in KNOWLEDGE_DIR.glob("*.md"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        articles.append({
            "file_name": file_path.name,
            "content": content
        })

    return articles


def retrieve_knowledge(query):

    articles = load_knowledge_articles()

    query_words = set(
        query.lower().split()
    )

    scored_articles = []

    for article in articles:

        content_words = set(
            article["content"].lower().split()
        )

        matched_words = query_words.intersection(
            content_words
        )

        score = len(matched_words)

        if score > 0:

            scored_articles.append({
                "file_name": article["file_name"],
                "content": article["content"],
                "score": score,
                "matched_words": list(matched_words)
            })

    scored_articles.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return scored_articles

def get_best_knowledge(query):

    results = retrieve_knowledge(query)

    if not results:
        return None

    return results[0]
