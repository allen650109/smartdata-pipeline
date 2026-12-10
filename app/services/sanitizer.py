import re
import pandas as pd

class DataSanitizer:
    PHONE_PATTERN = re.compile(r'09\d{2}-?\d{3}-?\d{3}')
    TW_ID_PATTERN = re.compile(r'[A-Z][1289]\d{8}')
    EMAIL_PATTERN = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')

    @staticmethod
    def mask_name(name: str) -> str:
        if not isinstance(name, str) or not name.strip(): return '未知'
        name = name.strip()
        if len(name) == 2: return name[0] + 'O'
        elif len(name) >= 3: return name[0] + 'O' * (len(name) - 2) + name[-1]
        return 'O'

    @classmethod
    def mask_sensitive_text(cls, text: str) -> str:
        if not isinstance(text, str): return ''
        text = cls.PHONE_PATTERN.sub('[PHONE_MASKED]', text)
        text = cls.TW_ID_PATTERN.sub('[ID_MASKED]', text)
        text = cls.EMAIL_PATTERN.sub('[EMAIL_MASKED]', text)
        return text

    def process_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        cleaned_df = df.replace(r'^\s*$', pd.NA, regex=True)
        cleaned_df = cleaned_df.dropna(how='all')
        cleaned_df.columns = [col.strip().lower() for col in cleaned_df.columns]
        if 'name' in cleaned_df.columns: cleaned_df['name'] = cleaned_df['name'].apply(self.mask_name)
        if 'note' in cleaned_df.columns: cleaned_df['note'] = cleaned_df['note'].apply(self.mask_sensitive_text)
        return cleaned_df
