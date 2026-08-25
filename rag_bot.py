from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore= Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings)

retriever= vectorstore.as_retriever(search_kwargs={"k":3})

template = """You are a helpful customer support assistant.
Answer the question using ONLY the context below.
If the answer is not in the context, say 
"I'am sorry, I don't have that information."

Context: {context}
Question: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

llm = ChatOpenAI(model="gpt-4o-mini",temperature=0)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs,
    "question": RunnablePassthrough() }
    | prompt #question + chunks
    | llm #openai - gpt4o mini
    | StrOutputParser() #parsed and polished by parser
)

def ask(question: str) -> str:
    return rag_chain.invoke(question)

if __name__ == "__main__":
    for q in [
        "what is your support hours?",
        "how do i get a refund?"
    ]:
        print("Q:",q)
        print("A:",ask(q))
        print("----"*40)