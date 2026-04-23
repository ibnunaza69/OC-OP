#!/usr/bin/env python3
import csv
import json
import re
import sys
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path

import requests

BASE = "https://dev-emisgtk.kemenag.go.id"
LOGIN_URL = f"{BASE}/login"
PENGAJUAN_URL = f"{BASE}/tunjangan/pengajuan-insentif/ptk/"
WORKSPACE = Path("/home/msppmh/.openclaw/workspace")
ACTIVE_CSV = WORKSPACE / "operator_MA/EMISGTK/automation/aktivasi_ptk_batch_result_2026-04-22.csv"
SECURE_JSON = WORKSPACE / "operator_MA/shared/.secrets/emisgtk_ptk_accounts.json"
OUT_DIR = WORKSPACE / "operator_MA/EMISGTK/automation"
META_CSV = OUT_DIR / "daftar_ptk_jenis_kelamin_dari_nik.csv"
LATEST_CSV = OUT_DIR / "insentif_non_asn_check_latest.csv"
LATEST_MD = OUT_DIR / "insentif_non_asn_check_latest.md"
LATEST_JSON = OUT_DIR / "insentif_non_asn_check_latest.json"
LATEST_COMPACT_MD = OUT_DIR / "insentif_non_asn_check_latest_compact.md"


class InputParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.inputs = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "input":
            self.inputs.append(dict(attrs))


@dataclass
class Account:
    nama: str
    username: str
    password: str


def load_accounts() -> list[Account]:
    if not SECURE_JSON.exists():
        raise FileNotFoundError(f"secure credential file not found: {SECURE_JSON}")
    data = json.loads(SECURE_JSON.read_text(encoding="utf-8"))
    return [Account(**row) for row in data]


def load_active_users() -> dict[str, dict]:
    with ACTIVE_CSV.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return {row["Username"]: row for row in rows if row["login"] == "berhasil"}


def load_people_meta() -> dict[str, dict[str, str]]:
    meta: dict[str, dict[str, str]] = {}
    if not META_CSV.exists():
        return meta

    with META_CSV.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            nama_key = row.get("nama", "").strip().lower()
            if not nama_key:
                continue
            meta[nama_key] = {
                "fungsi": (row.get("fungsi") or "Belum diketahui").strip() or "Belum diketahui",
                "jenis_kelamin": (row.get("jenis_kelamin") or "Belum diketahui").strip() or "Belum diketahui",
            }
    return meta


def parse_page(text: str) -> dict:
    detail_ids = re.findall(r'/tunjangan/pengajuan-insentif/ptk/(\d+)/', text)
    status_tokens = []
    for label in ["Diajukan", "Disetujui", "Ditolak", "Belum"]:
        count = len(re.findall(r">\s*" + re.escape(label) + r"\s*<", text, re.I))
        if count:
            status_tokens.append(f"{label}:{count}")

    first_row_summary = ""
    m = re.search(
        r"Status Pengajuan</th>.*?Status Penetapan</th>.*?Status SPTJM</th>.*?Status Upload</th>(.*?)href=\"/tunjangan/pengajuan-insentif/ptk/(\d+)/\"",
        text,
        re.I | re.S,
    )
    if m:
        snippet = m.group(1)
        found = []
        for label in ["Diajukan", "Disetujui", "Ditolak", "Belum"]:
            found += [label] * len(re.findall(re.escape(label), snippet, re.I))
        if found:
            first_row_summary = " | ".join(found[:6])

    if detail_ids:
        page_status = "sudah_mengajukan"
    else:
        page_status = "belum_mengajukan"

    return {
        "page_status": page_status,
        "detail_count": len(detail_ids),
        "detail_ids": ";".join(detail_ids[:10]),
        "status_tokens": ";".join(status_tokens),
        "first_row_summary": first_row_summary,
        "has_create_button": "Buat Pengajuan" in text,
    }


def login_and_fetch(username: str, password: str) -> dict:
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0"})

    r = s.get(LOGIN_URL, timeout=30)
    p = InputParser()
    p.feed(r.text)
    csrf = next((i.get("value", "") for i in p.inputs if i.get("name") == "csrfmiddlewaretoken"), "")

    r2 = s.post(
        LOGIN_URL,
        data={"csrfmiddlewaretoken": csrf, "email": username, "password": password},
        allow_redirects=True,
        timeout=30,
    )

    if "/dashboard/" not in r2.url:
        msg = "login_gagal"
        text = r2.text.lower()
        if "akun anda tidak aktif" in text:
            msg = "akun_tidak_aktif"
        elif "email dan password tidak sesuai" in text or "password" in text:
            msg = "credential_tidak_sesuai"
        return {"login_ok": False, "error": msg}

    r3 = s.get(PENGAJUAN_URL, timeout=30)
    if r3.url.endswith("/login") or r3.status_code != 200:
        return {"login_ok": True, "error": "halaman_pengajuan_tidak_terakses", "http": r3.status_code}

    parsed = parse_page(r3.text)
    parsed["login_ok"] = True
    parsed["error"] = ""
    return parsed


def status_label(row: dict) -> str:
    if row.get("error"):
        return "bermasalah"
    if row.get("page_status") == "sudah_mengajukan":
        return "sudah"
    if row.get("page_status") == "belum_mengajukan":
        return "belum"
    return "tidak_diketahui"


def summarize_bucket(rows: list[dict]) -> str:
    if not rows:
        return "0"
    fungsi_map: dict[str, int] = {}
    for row in rows:
        fungsi = row.get("fungsi") or "Belum diketahui"
        fungsi_map[fungsi] = fungsi_map.get(fungsi, 0) + 1
    detail = ", ".join(f"{fungsi}:{jumlah}" for fungsi, jumlah in sorted(fungsi_map.items()))
    return f"{len(rows)} ({detail})"


def format_names(rows: list[dict], include_error: bool = False) -> str:
    if not rows:
        return "-"
    items = []
    for row in rows:
        label = f"{row['nama']} [{row.get('fungsi', 'Belum diketahui')}]"
        if include_error and row.get("error"):
            label += f" ({row['error']})"
        items.append(label)
    return ", ".join(items)


def split_by_gender(rows: list[dict]) -> dict[str, list[dict]]:
    buckets = {"Laki-laki": [], "Perempuan": [], "Belum diketahui": []}
    for row in rows:
        jk = row.get("jenis_kelamin") or "Belum diketahui"
        if jk not in buckets:
            jk = "Belum diketahui"
        buckets[jk].append(row)
    return buckets


def build_markdown(results: list[dict]) -> str:
    sudah = [r for r in results if status_label(r) == "sudah"]
    belum = [r for r in results if status_label(r) == "belum"]
    bermasalah = [r for r in results if status_label(r) == "bermasalah"]

    lines = []
    lines.append("# Laporan Pengajuan Insentif Non-ASN EMISGTK")
    lines.append("")
    lines.append(f"- Total dicek: {len(results)}")
    lines.append(f"- Sudah mengajukan: {len(sudah)}")
    lines.append(f"- Belum mengajukan: {len(belum)}")
    lines.append(f"- Akun bermasalah: {len(bermasalah)}")
    lines.append("")

    for title, rows, include_error in [
        ("Sudah mengajukan", sudah, False),
        ("Belum mengajukan", belum, False),
        ("Akun bermasalah", bermasalah, True),
    ]:
        lines.append(f"## {title}")
        buckets = split_by_gender(rows)
        for jk in ["Laki-laki", "Perempuan", "Belum diketahui"]:
            subset = buckets[jk]
            if not subset:
                continue
            lines.append(f"### {jk} — {summarize_bucket(subset)}")
            for i, row in enumerate(subset, start=1):
                extra = ""
                if not include_error and row.get("detail_count"):
                    extra = f" — detail {row['detail_count']}"
                    if row.get("first_row_summary"):
                        extra += f" — {row['first_row_summary']}"
                if include_error and row.get("error"):
                    extra = f" — {row['error']}"
                lines.append(f"{i}. {row['nama']} [{row.get('fungsi', 'Belum diketahui')}]{extra}")
        if not any(buckets.values()):
            lines.append("- Tidak ada")
        lines.append("")

    return "\n".join(lines)


def build_compact_markdown(results: list[dict]) -> str:
    buckets = {
        "sudah": [r for r in results if status_label(r) == "sudah"],
        "belum": [r for r in results if status_label(r) == "belum"],
        "bermasalah": [r for r in results if status_label(r) == "bermasalah"],
    }
    lines = []
    lines.append("EMISGTK • Insentif Non-ASN")
    lines.append(
        f"Total {len(results)} | Sudah {len(buckets['sudah'])} | Belum {len(buckets['belum'])} | Bermasalah {len(buckets['bermasalah'])}"
    )

    labels = {
        "sudah": "SUDAH",
        "belum": "BELUM",
        "bermasalah": "BERMASALAH",
    }
    for key in ["sudah", "belum", "bermasalah"]:
        lines.append("")
        lines.append(labels[key])
        by_gender = split_by_gender(buckets[key])
        for jk in ["Laki-laki", "Perempuan", "Belum diketahui"]:
            subset = by_gender[jk]
            if not subset:
                continue
            prefix = "L" if jk == "Laki-laki" else "P" if jk == "Perempuan" else "?"
            lines.append(f"- {prefix}: {format_names(subset, include_error=(key == 'bermasalah'))}")
    return "\n".join(lines)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    active_users = load_active_users()
    people_meta = load_people_meta()
    accounts = [a for a in load_accounts() if a.username in active_users]
    results = []

    for idx, acc in enumerate(accounts, start=1):
        info = login_and_fetch(acc.username, acc.password)
        meta = people_meta.get(acc.nama.strip().lower(), {})
        row = {
            "nama": acc.nama,
            "username": acc.username,
            "fungsi": meta.get("fungsi", "Belum diketahui"),
            "jenis_kelamin": meta.get("jenis_kelamin", "Belum diketahui"),
            "emisgtk_active_status": active_users[acc.username]["status"],
            **info,
        }
        results.append(row)
        print(f"[{idx}/{len(accounts)}] {acc.nama} => {row.get('page_status') or row.get('error')}")

    fieldnames = [
        "nama",
        "username",
        "fungsi",
        "jenis_kelamin",
        "emisgtk_active_status",
        "login_ok",
        "error",
        "page_status",
        "detail_count",
        "detail_ids",
        "status_tokens",
        "first_row_summary",
        "has_create_button",
    ]
    with LATEST_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in results:
            w.writerow({k: row.get(k, "") for k in fieldnames})

    LATEST_JSON.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    LATEST_MD.write_text(build_markdown(results), encoding="utf-8")
    LATEST_COMPACT_MD.write_text(build_compact_markdown(results), encoding="utf-8")

    sudah = [r for r in results if r.get("page_status") == "sudah_mengajukan"]
    belum = [r for r in results if r.get("page_status") == "belum_mengajukan"]
    bermasalah = [r for r in results if r.get("error")]
    print(json.dumps({
        "total": len(results),
        "sudah_mengajukan": len(sudah),
        "belum_mengajukan": len(belum),
        "bermasalah": len(bermasalah),
        "latest_md": str(LATEST_MD),
        "latest_compact_md": str(LATEST_COMPACT_MD),
        "latest_csv": str(LATEST_CSV),
    }, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
