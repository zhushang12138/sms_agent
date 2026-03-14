from agent.intent_recognizer import recognize_intent
from tools.sms_query_tool import SmsQueryTool
from agent.logic import process_sms_result
from rag.retriever import search_and_answer
from agent.memory_manager import MemoryManager


class SmsAgent:

    def __init__(self):

        self.tool = SmsQueryTool()
        self.memory = MemoryManager()

    def chat(self, user_input):

        self.memory.add("user", user_input)

        intent = recognize_intent(user_input)

        if intent != "SMS_QUERY":

            return "暂不支持该类型查询"

        import re

        mobile = re.findall(r'\d{11}', user_input)

        if not mobile:
            return "请提供手机号"

        mobile = mobile[0]

        result = self.tool.query(mobile)

        logic = process_sms_result(result)

        if logic:
            self.memory.add("assistant", logic)
            return logic

        answer = search_and_answer(user_input)

        self.memory.add("assistant", answer)

        self.memory.compress()

        return answer