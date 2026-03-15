import logging

from rag.vector_store import get_vector_store
from config import get_llm, MODEL_NAME


def search_and_answer(query, is_sms_query=False, history=None, error_code=None):

    client = get_llm()

    if not is_sms_query:
        prompt = f"""
你是一个友好的聊天助手。

请自然、友好地回应用户的话。

用户：{query}
"""

        messages = [{"role": "user", "content": prompt}]
        if history:
            messages = history + [{"role": "user", "content": query}]

        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages
        )

        return resp.choices[0].message.content

    store = get_vector_store()

    docs = store.similarity_search(error_code, k=10)
    logging.info(docs)
    docs = [d for d in docs if error_code in d.page_content]
    logging.info(docs)

    if not docs:
        return "短信发送失败，原因未知"

    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
根据以下文档分析短信发送失败原因并给出解决方案：

错误码：{error_code}

参考文档:
{context}

请详细说明：
1. 失败原因
2. 解决方案
3. 预防措施
"""

    messages = [{"role": "user", "content": prompt}]
    if history:
        messages = history + [{"role": "user", "content": prompt}]

    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages
    )

    return resp.choices[0].message.content
