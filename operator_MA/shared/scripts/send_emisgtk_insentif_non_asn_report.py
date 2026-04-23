#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

WORKSPACE = Path('/home/msppmh/.openclaw/workspace')
CHECK_SCRIPT = WORKSPACE / 'operator_MA/shared/scripts/check_emisgtk_insentif_non_asn.py'
LATEST_JSON = WORKSPACE / 'operator_MA/EMISGTK/automation/insentif_non_asn_check_latest.json'
STATE_JSON = WORKSPACE / 'operator_MA/EMISGTK/automation/insentif_non_asn_last_sent_state.json'
TARGET = '6186239554'
CHANNEL = 'telegram'
ACCOUNT = 'default'


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def load_json(path: Path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding='utf-8'))


def current_snapshot(rows: list[dict]) -> dict[str, dict]:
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
    return snapshot


def label_status(status: str) -> str:
    return {
        'sudah_mengajukan': 'SUDAH',
        'belum_mengajukan': 'BELUM',
        'bermasalah': 'BERMASALAH',
        'tidak_diketahui': 'TIDAK DIKETAHUI',
    }.get(status, status.upper())


def gender_prefix(jk: str) -> str:
    if jk == 'Laki-laki':
        return 'L'
    if jk == 'Perempuan':
        return 'P'
    return '?'


def row_line(row: dict) -> str:
    base = f"- {row['nama']} [{gender_prefix(row.get('jenis_kelamin', 'Belum diketahui'))}/{row.get('fungsi', 'Belum diketahui')}]"
    if row.get('status') == 'bermasalah' and row.get('error'):
        return base + f" → BERMASALAH ({row['error']})"
    extra = f" ({row['summary']})" if row.get('summary') else ''
    return base + f" → {label_status(row.get('status', 'tidak_diketahui'))}{extra}"


def build_message(rows: list[dict], previous: dict[str, dict]):
    now = current_snapshot(rows)
    changes = []
    for username, row in now.items():
        old = previous.get(username)
        if old != row:
            changes.append(row)

    if not previous:
        intro = 'Laporan awal otomatis EMISGTK • Insentif Non-ASN'
    elif changes:
        intro = 'Update perubahan EMISGTK • Insentif Non-ASN'
    else:
        return None, now

    counts = {
        'sudah': sum(1 for r in now.values() if r['status'] == 'sudah_mengajukan'),
        'belum': sum(1 for r in now.values() if r['status'] == 'belum_mengajukan'),
        'bermasalah': sum(1 for r in now.values() if r['status'] == 'bermasalah'),
    }

    lines = [intro, '', f"Total {len(now)} | Sudah {counts['sudah']} | Belum {counts['belum']} | Bermasalah {counts['bermasalah']}"]
    if changes:
        lines += ['', f'Perubahan: {len(changes)} akun']
        by_status = {'sudah_mengajukan': [], 'belum_mengajukan': [], 'bermasalah': []}
        for row in changes:
            key = row['status'] if row['status'] in by_status else 'bermasalah'
            by_status[key].append(row)
        for key, title in [('sudah_mengajukan', 'MENJADI SUDAH'), ('belum_mengajukan', 'MENJADI BELUM'), ('bermasalah', 'BERMASALAH')]:
            bucket = by_status[key]
            if not bucket:
                continue
            lines += ['', title]
            for row in sorted(bucket, key=lambda r: (r.get('jenis_kelamin', ''), r['nama'].lower())):
                lines.append(row_line(row))
    return '\n'.join(lines), now


def send_message(msg: str) -> int:
    send = run([
        'openclaw', 'message', 'send',
        '--account', ACCOUNT,
        '--channel', CHANNEL,
        '--target', TARGET,
        '--message', msg,
    ])
    sys.stdout.write(send.stdout)
    sys.stderr.write(send.stderr)
    return send.returncode


def main() -> int:
    check = run(['python3', str(CHECK_SCRIPT)])
    if check.returncode != 0:
        msg = (
            'Laporan otomatis Insentif Non-ASN EMISGTK gagal dijalankan.\n\n'
            f'Exit: {check.returncode}\n'
            f'Stdout:\n{check.stdout[-1500:]}\n\n'
            f'Stderr:\n{check.stderr[-1500:]}'
        )
        return send_message(msg)

    rows = load_json(LATEST_JSON, [])
    previous = load_json(STATE_JSON, {})
    msg, snapshot = build_message(rows, previous)
    if msg is None:
        print('no changes; nothing sent')
        STATE_JSON.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding='utf-8')
        return 0

    rc = send_message(msg)
    if rc == 0:
        STATE_JSON.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding='utf-8')
    return rc


if __name__ == '__main__':
    raise SystemExit(main())
