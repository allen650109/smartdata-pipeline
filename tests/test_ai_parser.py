from app.services.ai_parser import AIParser

def test_mock_hardware_issue():
    parser = AIParser(api_key=None)
    res = parser.parse_ticket('客戶身分證[ID_MASKED]，反映昨天買的筆電螢幕閃爍')
    assert res['category'] == '硬體故障'
    assert res['urgency'] == '高'
    assert res['engine_mode'] == 'MOCK'

def test_mock_refund_issue():
    parser = AIParser(api_key=None)
    res = parser.parse_ticket('詢問退貨進度，信箱 [EMAIL_MASKED]')
    assert res['category'] == '退換貨申請'
    assert res['urgency'] == '中'
