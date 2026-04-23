#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

WORKSPACE = Path('/home/msppmh/.openclaw/workspace')
CHECK_SCRIPT = WORKSPACE / 'operator_MA/shared/scripts/check_emisgtk_insentif_non_asn.py'
LATEST_MD = WORKSPACE / 'operator_MA/EMISGTK/automation/insentif_non_asn_check_latest.md'
TARGET = '6186239554'
CHANNEL = 'telegram'
ACCOUNT = 'default'


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def main() -> int:
    check = run(['python3', str(CHECK_SCRIPT)])
    if check.returncode != 0:
        msg = (
            'Laporan otomatis Insentif Non-ASN EMISGTK gagal dijalankan.\n\n'
            f'Exit: {check.returncode}\n'
            f'Stdout:\n{check.stdout[-1500:]}\n\n'
            f'Stderr:\n{check.stderr[-1500:]}'
        )
        send = run([
            'openclaw', 'message', 'send',
            '--account', ACCOUNT,
            '--channel', CHANNEL,
            '--target', TARGET,
            '--message', msg,
        ])
        sys.stdout.write(send.stdout)
        sys.stderr.write(send.stderr)
        return check.returncode

    if not LATEST_MD.exists():
        msg = 'Laporan otomatis Insentif Non-ASN EMISGTK gagal: file markdown hasil tidak ditemukan.'
    else:
        body = LATEST_MD.read_text(encoding='utf-8').strip()
        msg = 'Laporan otomatis EMISGTK — Insentif Non-ASN\n\n' + body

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


if __name__ == '__main__':
    raise SystemExit(main())
