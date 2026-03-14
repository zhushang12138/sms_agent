from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import Docx2txtLoader

def load_document(path):

    if path.endswith(".pdf"):
        loader = PyPDFLoader(path)

    elif path.endswith(".docx") or path.endswith(".doc"):
        loader = Docx2txtLoader(path)

    else:
        raise Exception("不支持的文档类型")

    return loader.load()