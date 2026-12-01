from pathlib import Path
import re


KNOWLEDGE_DIR = Path("knowledge")

MIN_RELEVANCE_SCORE = 8


NORMALIZATION_MAP = {
    "processor utilization": "cpu",
    "processor usage": "cpu",
    "processor": "cpu",
    "virtual machine": "vm",
    "kubernetes": "aks",
    "crashloopbackoff": "pod restart"
}


def normalize_text(text):

    normalized = text.lower()

    for source, target in NORMALIZATION_MAP.items():
        normalized = normalized.replace(
            source,
            target
        )

    normalized = re.sub(
        r"[^a-z0-9\s-]",
        " ",
        normalized
    )

    normalized = re.sub(
        r"\s+",
        " ",
        normalized
    )

    return normalized.strip()


def parse_metadata(content):

    resource_type = None
    issue_type = None
    keywords = []

    for line in content.splitlines():

        if line.startswith("Resource-Type:"):

            resource_type = line.split(
                ":",
                1
            )[1].strip().lower()

        elif line.startswith("Issue-Type:"):

            issue_type = line.split(
                ":",
                1
            )[1].strip().lower()

        elif line.startswith("Keywords:"):

            keyword_text = line.split(
                ":",
                1
            )[1]

            keywords = [
                normalize_text(keyword.strip())
                for keyword in keyword_text.split(",")
            ]

    return {
        "resource_type": resource_type,
        "issue_type": issue_type,
        "keywords": keywords
    }


def load_knowledge_articles():

    articles = []

    for file_path in KNOWLEDGE_DIR.glob("*.md"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        metadata = parse_metadata(
            content
        )

        articles.append({
            "file_name": file_path.name,
            "content": content,
            "resource_type": metadata["resource_type"],
            "issue_type": metadata["issue_type"],
            "keywords": metadata["keywords"]
        })

    return articles

def detect_resource_type(query):

    normalized = normalize_text(query)

    if "aks" in normalized:
        return "aks"

    if "vm" in normalized:
        return "virtual-machine"

    return None


def detect_issue_type(query):

    normalized = normalize_text(query)

    if (
        "high cpu" in normalized
        or "cpu high" in normalized
        or "cpu above" in normalized
        or "cpu utilization" in normalized
    ):
        return "high-cpu"

    if (
        "high memory" in normalized
        or "memory pressure" in normalized
        or "low memory" in normalized
    ):
        return "high-memory"

    if (
        "pod restart" in normalized
        or "crashloop" in normalized
    ):
        return "pod-restart"

    return None

def score_article(
    article,
    query,
    query_resource_type,
    query_issue_type
):

    score = 0

    matched_keywords = []

    normalized_query = normalize_text(
        query
    )

    # Strongest signal:
    # exact issue-type match

    if (
        query_issue_type
        and article["issue_type"] == query_issue_type
    ):

        score += 10


    # Next strongest signal:
    # resource-type match

    if (
        query_resource_type
        and article["resource_type"] == query_resource_type
    ):

        score += 5


    # Keyword matches

    for keyword in article["keywords"]:

        if keyword and keyword in normalized_query:

            score += 3

            matched_keywords.append(
                keyword
            )


    return {
        "score": score,
        "matched_keywords": matched_keywords
    }

def retrieve_knowledge(query):

    articles = load_knowledge_articles()

    query_resource_type = detect_resource_type(
        query
    )

    query_issue_type = detect_issue_type(
        query
    )

    results = []

    for article in articles:

        scoring = score_article(
            article,
            query,
            query_resource_type,
            query_issue_type
        )

        results.append({
            "file_name": article["file_name"],
            "content": article["content"],
            "resource_type": article["resource_type"],
            "issue_type": article["issue_type"],
            "score": scoring["score"],
            "matched_keywords": scoring["matched_keywords"]
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results

def get_best_knowledge(query):

    results = retrieve_knowledge(
        query
    )

    if not results:

        return {
            "retrieval_status": "no_match",
            "article": None,
            "relevance_score": 0,
            "message": "No internal knowledge articles are available."
        }

    best_result = results[0]

    if (
        best_result["score"]
        < MIN_RELEVANCE_SCORE
    ):

        return {
            "retrieval_status": "no_match",
            "article": None,
            "relevance_score": best_result["score"],
            "message": (
                "No sufficiently relevant "
                "internal knowledge article found."
            )
        }

    return {
        "retrieval_status": "matched",
        "article": best_result["file_name"],
        "relevance_score": best_result["score"],
        "resource_type": best_result["resource_type"],
        "issue_type": best_result["issue_type"],
        "matched_keywords": best_result["matched_keywords"],
        "content": best_result["content"]
    }



