from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """You are an expert in answering questions about a pizza restaurant.

Relevant reviews:
{reviews}

Question: {question}"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

def main():
    while True:
        question = input("Ask your question (q to quit): ")
        if question == "q":
            break

        reviews = retriever.invoke(question)
        result = chain.invoke({"reviews": reviews, "question": question})
        print(result)


if __name__ == "__main__":
    main()