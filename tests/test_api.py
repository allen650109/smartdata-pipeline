from fastapi.testclient import TestClient
from app.main import app
from app.db.database import init_db

init_db()
client = TestClient(app)

def test_health_endpoint():
    resp = client.get('/health')
    assert resp.status_code == 200
    assert resp.json()['status'] == 'healthy'

def test_upload_csv_endpoint():
    csv_content = 'name,note\n林大明,詢問退貨進度 0912345678\n'.encode('utf-8')
    resp = client.post('/upload-csv', files={'file': ('test.csv', csv_content, 'text/csv')})
    assert resp.status_code == 200
    data = resp.json()
    assert data['data'][0]['masked_name'] == '林O明'
    assert '[PHONE_MASKED]' in data['data'][0]['masked_note']
    assert data['data'][0]['category'] == '退換貨申請'
