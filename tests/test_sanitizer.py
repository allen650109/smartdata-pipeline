import pandas as pd
from app.services.sanitizer import DataSanitizer

def test_mask_name():
    assert DataSanitizer.mask_name('王小明') == '王O明'
    assert DataSanitizer.mask_name('陳大') == '陳O'
    assert DataSanitizer.mask_name('') == '未知'

def test_mask_sensitive_text():
    raw = '聯絡電話0912-345-678，身分證A123456789，信箱abc@test.com'
    masked = DataSanitizer.mask_sensitive_text(raw)
    assert '[PHONE_MASKED]' in masked
    assert '[ID_MASKED]' in masked
    assert '[EMAIL_MASKED]' in masked
    assert '0912' not in masked

def test_process_dataframe():
    df = pd.read_csv('sample_data/raw_customers.csv')
    result_df = DataSanitizer().process_dataframe(df)
    assert len(result_df) == 2
    assert result_df.iloc[0]['name'] == '王O明'
    assert '[ID_MASKED]' in result_df.iloc[0]['note']
