# SmartData Pipeline (企業級個資去識別化與 AI 數據結構化管線)

一套專為企業客服數據設計的自動化 **ETL -> AI 語意解析** 數據管線。透過上傳原始 CSV 檔案，系統自動執行個資遮罩並轉化為高度結構化的 JSON 數據，直接寫入關聯式資料庫，解決企業導入 Gemini API 等外部模型時的資安合規與資料格式不穩定痛點。

## 🏗️ 系統架構圖

\\mermaid
graph LR
    A[CSV 原始檔案] --> B[FastAPI 入口: POST /upload-csv]
    B --> C[DataSanitizer: 正則表達式個資遮罩]
    C --> D[AIParser: Gemini API / Mock 雙模式解析]
    D --> E[Pydantic Schema: 強制型別與格式驗證]
    E --> F[SQLite 資料庫: smartdata.db]
\
## 💡 核心技術亮點

- **低成本資安合規設計**：在數據傳送給 AI 模型前，先在本地端遮罩姓名、身分證字號、手機與 Email（Quasi-Identifiers），降低外部資料外洩風險。
- **高可用雙引擎容錯架構 (Graceful Degradation)**：支援無縫切換真實 Gemini API Key 與 Mock 模擬引擎，確保在無金鑰或網路隔離環境下仍能執行自動化測試與穩定降級。
- **微服務化與容器部署**：基於 FastAPI 架構並附帶 Dockerfile，可隨時打包並部署至主流雲端平台（如 Google Cloud Run、AWS ECS）。

## 🚀 快速啟動指南

\\ash
# 1. 安裝套件
pip install -r requirements.txt

# 2. 執行自動化測試（單元測試 + API 整合測試）
pytest tests/

# 3. 啟動 FastAPI 微服務
uvicorn app.main:app --reload

# 4. 瀏覽器開啟互動式 API 文件介面：
# http://127.0.0
\