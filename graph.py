from retriever import retrieve
from llm import generate_answer


def support_agent(question):

    documents = retrieve(question)

    response = generate_answer(
        question,
        documents
    )

    return response