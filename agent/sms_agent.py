import re
import logging
from agent.intent_recognizer import recognize_intent
from tools.sms_query_tool import SmsQueryTool
from agent.logic import process_sms_result
from rag.retriever import search_and_answer
from agent.memory_manager import MemoryManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SmsAgent:

    def __init__(self):

        self.tool = SmsQueryTool()
        self.memory = MemoryManager()

    def chat(self, user_input):
        logger.info(f"📥 收到用户输入：{user_input}")

        self.memory.add("user", user_input)
        intent = recognize_intent(user_input)

        if intent == "OTHER":
            history = self.memory.get()
            answer = search_and_answer(user_input, is_sms_query=False, history=history)
            self.memory.add("assistant", answer)
            self.memory.compress()
            return answer

        if intent != "SMS_QUERY":
            return "暂不支持该类型查询"

        mobile = re.findall(r'\d{11}', user_input)
        if not mobile:
            return "请提供手机号"

        mobile = mobile[0]
        logger.info(f"🔍 准备查询手机号：{mobile}")

        result = self.tool.query(mobile)

        logic, error_info = process_sms_result(result)

        if logic:
            self.memory.add("assistant", logic)
            return logic

        history = self.memory.get()
        answer = search_and_answer(
            f"分析短信发送失败原因",
            is_sms_query=True,
            history=history,
            error_code=error_info
        )

        self.memory.add("assistant", answer)
        self.memory.compress()

        return answer
