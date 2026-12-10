from pydantic import BaseModel, Field
from typing import Literal

class CustomerTicketSchema(BaseModel):
    category: Literal['硬體故障', '退換貨申請', '帳務問題', '一般諮詢'] = Field(description='客訴問題分類')
    urgency: Literal['高', '中', '低'] = Field(description='處理緊急程度')
    sentiment: Literal['負面', '中性', '正面'] = Field(description='客戶情緒傾向')
    summary: str = Field(description='20字以內的核心問題摘要')
