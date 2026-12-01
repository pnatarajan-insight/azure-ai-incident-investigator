from app.knowledge_retriever import (
    get_best_knowledge
)


test_queries = [

    "Azure VM high CPU",

    "Virtual machine processor utilization above 90%",

    "Azure VM high memory",

    "AKS pod CrashLoopBackOff",

    "Azure VPN BGP disconnected",

    "Azure Storage account latency"
]


for query in test_queries:

    print()
    print("=" * 60)

    print(
        f"Query: {query}"
    )

    print("=" * 60)

    result = get_best_knowledge(
        query
    )

    print(
        f"Status : {result['retrieval_status']}"
    )

    print(
        f"Article: {result['article']}"
    )

    print(
        f"Score  : {result['relevance_score']}"
    )

    if (
        result["retrieval_status"]
        == "matched"
    ):

        print(
            f"Issue Type: {result['issue_type']}"
        )

        print(
            "Matched Keywords:",
            result["matched_keywords"]
        )

    else:

        print(
            f"Reason: {result['message']}"
        )
