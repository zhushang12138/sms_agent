import requests


class SmsQueryTool:

    API = "http://sms.dc.servyou-it.com/hummer/manager/trace/status/query"

    def query(self, mobile):

        params = {
            "mobile": mobile,
            "pageIndex": 1,
            "pageSize": 10,
            "start": "2026-03-10 00:00:00",
            "end": "2026-03-14 00:00:00"
        }

        headers = {
            "Content-Type": "application/json"
        }

        response = requests.post(self.API, params=params, headers=headers)

        return response.json()