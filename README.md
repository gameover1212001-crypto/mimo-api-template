# Mimo API Template

Template project Python CLI untuk submit / interact dengan API.  
Struktur clean, env-based config, siap di-extend.

## Stack
- Python 3.11+
- httpx
- python-dotenv
- typer (CLI)
- rich (output)

## Setup
```bash
git clone https://github.com/<username>/mimo-api-template.git
cd mimo-api-template
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env`:
```env
API_BASE_URL=https://example.com/api
API_KEY=isi_token_lo_disini
```

## Pakai
```bash
python -m mimo.cli ping
python -m mimo.cli submit --data '{"hello":"world"}'
```

## Struktur
```text
mimo-api-template/
├─ mimo/
│  ├─ __init__.py
│  ├─ cli.py
│  ├─ client.py
│  └─ config.py
├─ tests/
│  └─ test_client.py
├─ .env.example
├─ .gitignore
├─ requirements.txt
├─ README.md
└─ LICENSE
```

## Catatan
- Project ini **template**, bukan klien resmi Mimo / Xiaomi.
- Pakai untuk akun + endpoint yang lo punya akses.
- Jangan commit file `.env`.
