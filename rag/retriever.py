from rag.vector_store import get_vector_store
from config import get_llm, MODEL_NAME


def search_and_answer(query):

    store = get_vector_store()

    docs = store.similarity_search(query, k=3)

    if not docs:
        return "短信发送失败，原因未知"

    context = "\n".join([d.page_content for d in docs])

    client = get_llm()

    prompt = f"""
根据以下文档解释短信发送失败原因并给出解决方案：

文档:
{context}

问题:
{query}
"""

    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return resp.choices[0].message.content