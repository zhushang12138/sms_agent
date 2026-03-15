def process_sms_result(result):
    if not result["success"]:
        return "短信发送失败，系统返回异常", None

    data = result.get("data")

    if not data:
        return "未查询到短信记录", None

    record = data[0]

    if record["resultCode"] == "200":

        return f"""
短信发送成功

手机号：{record['mobile']}
发送时间：{record['sendDate']}
网关：{record['gatewayName']}
内容：{record['content']}

如果用户未收到短信，建议：
1. 重启手机
2. 检查短信拦截
""", None
    else:
        resultCode = record.get("resultCode", "未知")
        return None, resultCode
