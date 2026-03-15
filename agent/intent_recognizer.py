from config import get_llm, MODEL_NAME


def recognize_intent(user_input):
    client = get_llm()

    prompt = f"""
你是意图识别系统，只负责分类用户意图。

任务：判断用户输入是否包含查询短信发送情况的需求。

规则：
- 如果用户提供了手机号（11 位数字）或明确要查短信发送状态，返回：SMS_QUERY
- 否则返回：OTHER

注意：
- 只返回 SMS_QUERY 或 OTHER，不要有任何其他内容
- 不要解释原因

用户输入：{user_input}

你的回答：
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    intent = response.choices[0].message.content.strip().upper()

    if "SMS_QUERY" in intent:
        return "SMS_QUERY"
    return "OTHER"
