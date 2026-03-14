import os

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import DashScopeEmbeddings
vector_store = None


def get_vector_store():

    global vector_store

    if vector_store is None:

        embeddings = DashScopeEmbeddings(
            model="text-embedding-v2",
        dashscope_api_key = os.getenv("BAILIAN_API_KEY")
        )

        vector_store = FAISS.from_texts(["初始化"], embeddings)

    return vector_store


def add_docs(docs):

    store = get_vector_store()

    store.add_documents(docs)