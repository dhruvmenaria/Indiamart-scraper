import pandas as pd
import json
import os
from datetime import datetime

class DataExporter:
    def __init__(self, output_dir='output'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    def to_csv(self, data, filename=None):
        if not filename:
            filename = f'suppliers_{self.timestamp}.csv'
        filepath = os.path.join(self.output_dir, filename)
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False, encoding='utf-8')
        print(f"Saved CSV: {filepath} ({len(data)} records)")
        return filepath
    
    def to_json(self, data, filename=None):
        if not filename:
            filename = f'suppliers_{self.timestamp}.json'
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Saved JSON: {filepath} ({len(data)} records)")
        return filepath
    
    def to_excel(self, data, filename=None):
        if not filename:
            filename = f'suppliers_{self.timestamp}.xlsx'
        filepath = os.path.join(self.output_dir, filename)
        df = pd.DataFrame(data)
        df.to_excel(filepath, index=False)
        print(f"Saved Excel: {filepath} ({len(data)} records)")
        return filepath
