import os
import json
import urllib.request
from app.models.schemas import CustomerTicketSchema

class AIParser:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')

    def _mock_parse(self, masked_text: str) -> CustomerTicketSchema:
        if any(k in masked_text for k in ['閃爍', '故障', '壞', '無法開機']):
            return CustomerTicketSchema(category='硬體故障', urgency='高', sentiment='負面', summary='設備硬體異常需緊急檢修')
        elif any(k in masked_text for k in ['退貨', '退款', '換貨']):
            return CustomerTicketSchema(category='退換貨申請', urgency='中', sentiment='中性', summary='客戶詢問退換貨處理進度')
        return CustomerTicketSchema(category='一般諮詢', urgency='低', sentiment='中性', summary='一般業務或產品資訊詢問')

    def parse_ticket(self, masked_text: str) -> dict:
        if not self.api_key:
            result = self._mock_parse(masked_text)
            data = result.model_dump()
            data['engine_mode'] = 'MOCK'
            return data

        url = f'https://googleapis.com{self.api_key}'
        prompt = f'請分析以下已去識別化的客訴文字，並嚴格回傳 JSON 格式（包含 category, urgency, sentiment, summary）：{masked_text}'
        payload = {
            'contents': [{'parts': [{'text': prompt}]}],
            'generationConfig': {'responseMimeType': 'application/json'}
        }
        req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers={'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                res_json = json.loads(resp.read().decode('utf-8'))
                raw_text = res_json['candidates'][0]['content']['parts'][0]['text']
                validated = CustomerTicketSchema.model_validate_json(raw_text)
                data = validated.model_dump()
                data['engine_mode'] = 'GEMINI_API'
                return data
        except Exception:
            result = self._mock_parse(masked_text)
            data = result.model_dump()
            data['engine_mode'] = 'MOCK_FALLBACK'
            return data
