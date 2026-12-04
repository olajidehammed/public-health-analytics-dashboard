"""Build the standalone browser demo from the same synthetic CSV used by Streamlit."""
import json
from pathlib import Path
from analytics import read_records
ROOT = Path(__file__).resolve().parent

def main():
    template=(ROOT/'docs/template.html').read_text(encoding='utf-8')
    data=json.dumps(read_records(ROOT/'data/screenings.csv'),ensure_ascii=True,separators=(',',':')).replace('<','\\u003c')
    (ROOT/'docs/index.html').write_text(template.replace('/*__DATA__*/[]',data),encoding='utf-8')
if __name__=='__main__': main()
