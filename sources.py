"""Sources publiques et fonctions communes aux trois notebooks."""
from pathlib import Path
import json
import re
import hashlib
import unicodedata
from datetime import datetime, timezone
import requests

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
DATA.mkdir(exist_ok=True)
RESULTS.mkdir(exist_ok=True)
API = "https://data.gov.ma/data/api/3/action/package_search"
HTML = "https://data.gov.ma/data/fr/dataset/"
PDF = "https://data.gov.ma/data/fr/dataset/1972d4df-531f-45b6-82cb-6cc45c280c68/resource/3d5fb1db-190e-4593-ad34-f83d8f9c1ca2/download/pdr-ms-2022-2027.pdf"
DOCX = "https://data.gov.ma/data/fr/dataset/58999b09-b27c-4a7e-af5a-817ca91589d4/resource/6e5fb7c8-6b6c-4d70-8249-3662cd20b699/download/guide-des-23-musees-de-la-fnm.docx"

def simplify_catalog(payload):
    assert payload["success"]
    out = []
    for item in payload["result"]["results"]:
        # On ne conserve que les métadonnées publiques nécessaires au TP.
        out.append({
            "id": item["id"], "title": item["title"],
            "notes": item.get("notes") or "",
            "organization": (item.get("organization") or {}).get("title", ""),
            "groups": [g["title"] for g in item.get("groups", [])],
            "tags": [t["display_name"] for t in item.get("tags", [])],
            "formats": sorted({r["format"].upper() for r in item["resources"] if r.get("format")}),
            "license": item["license_id"],
            "url": "https://data.gov.ma/data/fr/dataset/" + item["name"]
        })
    return {"source": API, "parameters": {"rows": 1000, "sort": "name asc"},
            "count": payload["result"]["count"], "records": out}

def fetch_catalog():
    response = requests.get(API, params={"rows":1000,"sort":"name asc"}, timeout=60)
    response.raise_for_status()
    catalog = simplify_catalog(response.json())
    # Le catalogue peut évoluer; le snapshot reste la référence du rapport.
    catalog["retrieved_at_utc"] = datetime.now(timezone.utc).isoformat()
    return catalog

def download(url, filename):
    path = DATA / filename
    if not path.exists():
        response = requests.get(url, timeout=90)
        response.raise_for_status()
        path.write_bytes(response.content)
    return path

def load_catalog():
    return json.loads((DATA / "catalogue.json").read_text(encoding="utf-8"))

def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def text_normalize(text):
    return unicodedata.normalize("NFKC", str(text)).replace("’", "'").replace("–", "-").replace("—", "-")

def alpha_tokens(text):
    return re.findall(r"[^\W\d_]+", text_normalize(text).lower(), flags=re.UNICODE)

def is_french_dominant(text):
    letters = [c for c in text if c.isalpha()]
    latin = sum("LATIN" in unicodedata.name(c, "") for c in letters)
    return bool(letters) and latin/len(letters) >= .8
