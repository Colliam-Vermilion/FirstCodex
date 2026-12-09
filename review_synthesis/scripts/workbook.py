"""Rebuild the workbook from the UTF-8 CSV files and verify round-trip values."""
import csv
import hashlib
import re
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
SHEETS = [
    ('既有综述对照', 'review_overlap'), ('主题覆盖与章节判断', 'topic_coverage'),
    ('ES&T机制及引文', 'est_citation_audit'), ('265条初筛', 'screening_265'), ('逐项证据', 'claims'),
    ('实验关联', 'study_links'), ('未决问题', 'pending'),
    ('来源与口径', 'sources'), ('原件路径检查', 'assets'),
]

def data(name):
    with (ROOT / (name + '.csv')).open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.reader(handle))

def build():
    book = Workbook()
    book.remove(book.active)
    sources = {row[0] for row in data('sources')[1:]}
    fixed = {row[0] for row in data('screening_265')[1:]}
    assert len(fixed) == 265
    assert hashlib.sha256(('\n'.join(sorted(fixed))+'\n').encode()).hexdigest() == '0b81c63e7e380981aad3fdd5ee7f2e6e5e224f62cfbb7577283382357a469d98'
    for title, name in SHEETS:
        sheet = book.create_sheet(title)
        table = data(name)
        assert len({row[0] for row in table[1:]}) == len(table)-1, name
        for row in table:
            assert len(row) == len(table[0]), name
            if row != table[0] and '文献ID' in table[0]:
                assert row[table[0].index('文献ID')] in sources
            sheet.append(row)
        for cells in sheet.iter_rows():
            for c in cells:
                c.alignment = Alignment(vertical='top', wrap_text=True)
                if c.row == 1:
                    c.fill = PatternFill('solid', fgColor='245156')
                    c.font = Font(bold=True, color='FFFFFF')
                elif isinstance(c.value,str) and c.value.startswith('https://'):
                    c.hyperlink = c.value.split(' | ')[0]
                    c.font = Font(color='166A80', underline='single')
        for col, header in enumerate(table[0],1):
            width = 18 if re.search('键|ID|年份|分类|体裁|状态',header) else 34
            if '题名' in header or '理由' in header or '解释' in header:
                width = 48
            sheet.column_dimensions[get_column_letter(col)].width=width
        sheet.sheet_format.defaultRowHeight=60
        sheet.row_dimensions[1].height=36
        sheet.freeze_panes='B2'
        sheet.auto_filter.ref=sheet.dimensions
    target=ROOT/'phase1_evidence_map.xlsx'
    book.save(target)
    check=load_workbook(target,read_only=True)
    for title,name in SHEETS:
        decoded=[[v if v is not None else '' for v in r] for r in check[title].values]
        assert decoded == data(name), title
    check.close()

if __name__ == '__main__':
    build()
