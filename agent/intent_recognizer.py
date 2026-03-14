from config import get_llm, MODEL_NAME


def recognize_intent(user_input):

    client = get_llm()

    prompt = f"""
你是意图识别系统。

判断用户是否在查询短信发送情况。

如果是返回：
SMS_QUERY

否则返回：
OTHER

用户输入：
{user_input}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()