from config import get_llm, MODEL_NAME


class MemoryManager:

    def __init__(self):
        self.history = []

    def add(self, role, content):

        self.history.append({
            "role": role,
            "content": content
        })

    def get(self):
        return self.history

    def compress(self):

        if len(self.history) < 10:
            return

        client = get_llm()

        prompt = f"""
请总结以下对话为简短概要：

{self.history}
"""

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )

        summary = response.choices[0].message.content

        self.history = [
            {"role": "system", "content": "历史摘要:" + summary}
        ]