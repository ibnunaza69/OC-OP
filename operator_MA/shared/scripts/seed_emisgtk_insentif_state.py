#!/usr/bin/env python3
import json
from pathlib import Path

WORKSPACE = Path('/home/msppmh/.openclaw/workspace')
LATEST_JSON = WORKSPACE / 'operator_MA/EMISGTK/automation/insentif_non_asn_check_latest.json'
STATE_JSON = WORKSPACE / 'operator_MA/EMISGTK/automation/insentif_non_asn_last_sent_state.json'

rows = json.loads(LATEST_JSON.read_text(encoding='utf-8'))
snapshot = {}
for row in rows:
    snapshot[row['username']] = {
        'nama': row['nama'],
        'fungsi': row.get('fungsi', 'Belum diketahui'),
        'jenis_kelamin': row.get('jenis_kelamin', 'Belum diketahui'),
        'status': 'bermasalah' if row.get('error') else row.get('page_status', 'tidak_diketahui'),
        'error': row.get('error', ''),
        'summary': row.get('first_row_summary', ''),
    }
STATE_JSON.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'seeded {len(snapshot)} entries into {STATE_JSON}')
