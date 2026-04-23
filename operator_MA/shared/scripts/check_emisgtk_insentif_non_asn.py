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
BUAT_PENGAJUAN_URL = f"{BASE}/tunjangan/pengajuan-insentif/ptk/buat/"
NPWP_URL = f"{BASE}/identitas/biodata/?tab=npwp"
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


class FormFieldParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields: dict[str, dict] = {}
        self.current_select: str | None = None

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attrs = dict(attrs)
        if tag == "input":
            name = attrs.get("name") or attrs.get("id")
            if not name:
                return
            self.fields[name] = {
                "tag": "input",
                "type": attrs.get("type", "text"),
                "value": attrs.get("value", ""),
                "checked": "checked" in attrs,
            }
        elif tag == "select":
            name = attrs.get("name") or attrs.get("id")
            if not name:
                return
            self.current_select = name
            self.fields[name] = {
                "tag": "select",
                "value": "",
            }
        elif tag == "option" and self.current_select:
            if "selected" in attrs:
                self.fields[self.current_select]["value"] = attrs.get("value", "")

    def handle_endtag(self, tag):
        if tag.lower() == "select":
            self.current_select = None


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


def parse_validation_page(text: str) -> dict:
    m = re.search(r"Validasi Persyaratan.*?badge[^>]*>\s*(\d+)\s*/\s*(\d+)\s*<", text, re.I | re.S)
    validation_ok = None
    passed = total = None
    if m:
        passed = int(m.group(1))
        total = int(m.group(2))
        validation_ok = passed >= total
    return {
        "validation_passed": passed,
        "validation_total": total,
        "validation_ok": validation_ok,
    }


def parse_npwp_page(text: str) -> dict:
    parser = FormFieldParser()
    parser.feed(text)
    fields = parser.fields

    has_npwp = bool(fields.get("has_npwp", {}).get("checked"))
    no_npwp = (fields.get("no_npwp", {}).get("value") or "").strip()
    has_rekening = bool(fields.get("has_rekening", {}).get("checked"))
    k_bank = (fields.get("k_bank", {}).get("value") or "").strip()
    cabang_rekening = (fields.get("cabang_rekening", {}).get("value") or "").strip()
    no_rekening = (fields.get("no_rekening", {}).get("value") or "").strip()
    nama_rekening = (fields.get("nama_rekening", {}).get("value") or "").strip()
    nama_ibu = (fields.get("nama_ibu", {}).get("value") or "").strip()

    npwp_ok = has_npwp and bool(no_npwp)
    rekening_ok = has_rekening and all([k_bank, cabang_rekening, no_rekening, nama_rekening, nama_ibu])
    npwp_rekening_ok = npwp_ok and rekening_ok

    return {
        "has_npwp": has_npwp,
        "no_npwp_filled": bool(no_npwp),
        "has_rekening": has_rekening,
        "bank_selected": bool(k_bank),
        "cabang_rekening_filled": bool(cabang_rekening),
        "no_rekening_filled": bool(no_rekening),
        "nama_rekening_filled": bool(nama_rekening),
        "nama_ibu_filled": bool(nama_ibu),
        "npwp_rekening_ok": npwp_rekening_ok,
    }


def classify_belum_reason(validation: dict, npwp: dict) -> str:
    if validation.get("validation_ok") is False:
        return "validasi persyaratannya belum memenuhi syarat"
    if not npwp.get("npwp_rekening_ok", True):
        return "data NPWP & Rekening belum diisi/ belum lengkap"
    return "alasan belum terdeteksi"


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

    if parsed.get("page_status") == "belum_mengajukan":
        r4 = s.get(BUAT_PENGAJUAN_URL, timeout=30)
        validation = parse_validation_page(r4.text) if r4.status_code == 200 else {}
        r5 = s.get(NPWP_URL, timeout=30)
        npwp = parse_npwp_page(r5.text) if r5.status_code == 200 else {}
        parsed.update(validation)
        parsed.update(npwp)
        parsed["alasan_belum"] = classify_belum_reason(validation, npwp)
    else:
        parsed["alasan_belum"] = ""

    return parsed


def status_label(row: dict) -> str:
    if row.get("error"):
        return "bermasalah"
    if row.get("page_status") == "sudah_mengajukan":
        return "sudah"
    if row.get("page_status") == "belum_mengajukan":
        return "belum"
    return "tidak_diketahui"


def format_names(rows: list[dict], include_reason: bool = False, include_error: bool = False) -> str:
    if not rows:
        return "-"
    items = []
    for row in rows:
        label = row["nama"]
        if include_reason and row.get("alasan_belum"):
            label += f" | {row['alasan_belum']}"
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
    lines.append("SUDAH MENGAJUKAN")
    lines.append("")
    for jk in ["Laki-laki", "Perempuan", "Belum diketahui"]:
        subset = split_by_gender(sudah)[jk]
        if not subset:
            continue
        lines.append(jk)
        lines.append("")
        for row in subset:
            lines.append(f"• {row['nama']}")
        lines.append("")

    lines.append("BELUM MENGAJUKAN")
    lines.append("")
    for jk in ["Laki-laki", "Perempuan", "Belum diketahui"]:
        subset = split_by_gender(belum)[jk]
        if not subset:
            continue
        lines.append(jk)
        lines.append("")
        for row in subset:
            alasan = row.get("alasan_belum") or "alasan belum terdeteksi"
            lines.append(f"• {row['nama']} | {alasan}")
        lines.append("")

    if bermasalah:
        lines.append("AKUN BERMASALAH")
        lines.append("")
        for row in bermasalah:
            lines.append(f"• {row['nama']} | {row.get('error', 'bermasalah')}")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def build_compact_markdown(results: list[dict]) -> str:
    sudah = [r for r in results if status_label(r) == "sudah"]
    belum = [r for r in results if status_label(r) == "belum"]
    bermasalah = [r for r in results if status_label(r) == "bermasalah"]

    lines = []
    lines.append("SUDAH MENGAJUKAN")
    lines.append("")
    sudah_by_gender = split_by_gender(sudah)
    for jk in ["Laki-laki", "Perempuan", "Belum diketahui"]:
        subset = sudah_by_gender[jk]
        if not subset:
            continue
        lines.append(jk)
        lines.append("")
        for row in subset:
            lines.append(f"• {row['nama']}")
        lines.append("")

    lines.append("BELUM MENGAJUKAN")
    lines.append("")
    belum_by_gender = split_by_gender(belum)
    for jk in ["Laki-laki", "Perempuan", "Belum diketahui"]:
        subset = belum_by_gender[jk]
        if not subset:
            continue
        lines.append(jk)
        lines.append("")
        for row in subset:
            lines.append(f"• {row['nama']} | {row.get('alasan_belum') or 'alasan belum terdeteksi'}")
        lines.append("")

    if bermasalah:
        lines.append("AKUN BERMASALAH")
        lines.append("")
        for row in bermasalah:
            lines.append(f"• {row['nama']} | {row.get('error', 'bermasalah')}")

    return "\n".join(lines).strip() + "\n"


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
        "validation_passed",
        "validation_total",
        "validation_ok",
        "has_npwp",
        "no_npwp_filled",
        "has_rekening",
        "bank_selected",
        "cabang_rekening_filled",
        "no_rekening_filled",
        "nama_rekening_filled",
        "nama_ibu_filled",
        "npwp_rekening_ok",
        "alasan_belum",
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
