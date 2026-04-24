#!/usr/bin/env python3
import json
import subprocess
import sys
from datetime import datetime, UTC
from pathlib import Path
from zoneinfo import ZoneInfo

WORKSPACE = Path('/home/msppmh/.openclaw/workspace')
OPENCLAW_BIN = '/home/msppmh/.nvm/versions/node/v22.22.0/bin/openclaw'
CHECK_SCRIPT = WORKSPACE / 'operator_MA/shared/scripts/check_emisgtk_insentif_non_asn.py'
LATEST_JSON = WORKSPACE / 'operator_MA/EMISGTK/automation/insentif_non_asn_check_latest.json'
LATEST_COMPACT_MD = WORKSPACE / 'operator_MA/EMISGTK/automation/insentif_non_asn_check_latest_compact.md'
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
            'jenis_kelamin': row.get('jenis_kelamin', 'Belum diketahui'),
            'status': 'bermasalah' if row.get('error') else row.get('page_status', 'tidak_diketahui'),
            'error': row.get('error', ''),
            'alasan_belum': row.get('alasan_belum', ''),
        }
    return snapshot


def counts_summary(rows: list[dict]) -> str:
    def count_status(status: str) -> int:
        if status == 'bermasalah':
            return sum(1 for r in rows if r.get('error'))
        return sum(1 for r in rows if r.get('page_status') == status and not r.get('error'))

    def count_gender(status: str, gender: str) -> int:
        if status == 'bermasalah':
            return sum(1 for r in rows if r.get('error') and (r.get('jenis_kelamin') or 'Belum diketahui') == gender)
        return sum(1 for r in rows if not r.get('error') and r.get('page_status') == status and (r.get('jenis_kelamin') or 'Belum diketahui') == gender)

    sudah = count_status('sudah_mengajukan')
    belum = count_status('belum_mengajukan')
    bermasalah = count_status('bermasalah')
    total = len(rows)

    lines = [
        f'Total dicek: {total}',
        f"Sudah mengajukan: {sudah} (L: {count_gender('sudah_mengajukan', 'Laki-laki')}, P: {count_gender('sudah_mengajukan', 'Perempuan')}, ?: {count_gender('sudah_mengajukan', 'Belum diketahui')})",
        f"Belum mengajukan: {belum} (L: {count_gender('belum_mengajukan', 'Laki-laki')}, P: {count_gender('belum_mengajukan', 'Perempuan')}, ?: {count_gender('belum_mengajukan', 'Belum diketahui')})",
        f"Akun bermasalah: {bermasalah} (L: {count_gender('bermasalah', 'Laki-laki')}, P: {count_gender('bermasalah', 'Perempuan')}, ?: {count_gender('bermasalah', 'Belum diketahui')})",
    ]
    return '\n'.join(lines)


def send_message(msg: str) -> int:
    send = run([
        OPENCLAW_BIN, 'message', 'send',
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

    if not LATEST_COMPACT_MD.exists() or not LATEST_JSON.exists():
        return send_message('Laporan otomatis Insentif Non-ASN EMISGTK gagal: file laporan terbaru tidak ditemukan.')

    rows = load_json(LATEST_JSON, [])
    snapshot = current_snapshot(rows)
    previous = load_json(STATE_JSON, {})
    now = datetime.now(ZoneInfo('Asia/Jakarta')).strftime('%Y-%m-%d %H:%M WIB')

    if previous == snapshot:
        msg = (
            f'Laporan otomatis EMISGTK — {now}\n\n'
            'Belum ada perubahan/ tambahan yang mengajukan.\n\n'
            f'{counts_summary(rows)}'
        )
    else:
        body = LATEST_COMPACT_MD.read_text(encoding='utf-8').strip()
        msg = f'Laporan otomatis EMISGTK — {now}\n\n{body}'

    rc = send_message(msg)
    if rc == 0:
        STATE_JSON.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding='utf-8')
    return rc


if __name__ == '__main__':
    raise SystemExit(main())
