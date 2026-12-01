from app.knowledge_retriever import (
    get_best_knowledge
)


best_kb = get_best_knowledge(
    "azure vm high cpu"
)


print()
print("Best Knowledge Article")
print("======================")


if best_kb:

    print(
        f"Article: {best_kb['file_name']}"
    )

    print(
        f"Score: {best_kb['score']}"
    )

else:

    print("No suitable knowledge found.")
