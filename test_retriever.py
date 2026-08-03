from retriever import retrieve

query = "How can I reset my API credentials?"

results = retrieve(query)

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("-" * 40)
    print(doc.page_content)