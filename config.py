import os
from openai import OpenAI

BAILIAN_API_KEY = os.getenv("BAILIAN_API_KEY")

BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"

MODEL_NAME = "qwen-plus"

def get_llm():
    return OpenAI(
        api_key=BAILIAN_API_KEY,
        base_url=BASE_URL
    )