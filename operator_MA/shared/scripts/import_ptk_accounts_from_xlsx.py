#!/usr/bin/env python3
import json
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    if len(sys.argv) != 3:
        print("usage: import_ptk_accounts_from_xlsx.py <input.xlsx> <output.json>")
        return 2

    xlsx = Path(sys.argv[1])
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)

    ns = {
        'a': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
        'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    }
    rows = []

    with zipfile.ZipFile(xlsx) as z:
        shared = []
        if 'xl/sharedStrings.xml' in z.namelist():
            root = ET.fromstring(z.read('xl/sharedStrings.xml'))
            for si in root.findall('a:si', ns):
                shared.append(''.join(t.text or '' for t in si.findall('.//a:t', ns)))

        wb = ET.fromstring(z.read('xl/workbook.xml'))
        sheet = wb.find('a:sheets', ns)[0]
        rid = sheet.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']
        rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        relmap = {rel.attrib['Id']: rel.attrib['Target'] for rel in rels}
        root = ET.fromstring(z.read('xl/' + relmap[rid]))

        for row in root.findall('.//a:sheetData/a:row', ns)[1:]:
            vals = []
            for c in row.findall('a:c', ns):
                t = c.attrib.get('t')
                v = c.find('a:v', ns)
                val = ''
                if v is not None:
                    val = v.text or ''
                    if t == 's':
                        val = shared[int(val)]
                else:
                    isel = c.find('a:is', ns)
                    if isel is not None:
                        val = ''.join(t.text or '' for t in isel.findall('.//a:t', ns))
                vals.append(val)
            if len(vals) >= 4:
                rows.append({'nama': vals[1], 'username': vals[2], 'password': vals[3]})

    out.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'wrote {len(rows)} rows to {out}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
