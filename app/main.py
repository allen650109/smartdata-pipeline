import io
from contextlib import asynccontextmanager
import pandas as pd
from fastapi import FastAPI, UploadFile, File, HTTPException
from app.services.sanitizer import DataSanitizer
from app.services.ai_parser import AIParser
from app.db.database import init_db, save_ticket, get_all_tickets

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title='SmartData Pipeline API', description='自動化個資去識別化與 AI 數據結構化管線', version='1.0.0', lifespan=lifespan)

@app.get('/health')
def health_check():
    return {'status': 'healthy', 'service': 'SmartData Pipeline'}

@app.post('/upload-csv')
async def upload_and_process_csv(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail='僅支援上傳 .csv 檔案')
    content = await file.read()
    try:
        df = pd.read_csv(io.BytesIO(content))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'CSV 解析失敗: {e}')

    sanitizer = DataSanitizer()
    ai_parser = AIParser()
    cleaned_df = sanitizer.process_dataframe(df)

    results = []
    for _, row in cleaned_df.iterrows():
        masked_name = row.get('name', '未知')
        masked_note = row.get('note', '')
        ai_result = ai_parser.parse_ticket(masked_note)
        record = {'masked_name': masked_name, 'masked_note': masked_note, **ai_result}
        save_ticket(record)
        results.append(record)

    return {'filename': file.filename, 'processed_count': len(results), 'data': results}

@app.get('/tickets')
def list_tickets():
    return {'total': len(get_all_tickets()), 'tickets': get_all_tickets()}
