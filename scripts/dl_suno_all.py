# dl_suno_all.py
# EN: Download all discovered Suno ad pages, skip existing files, update manifest.
# IT: Scarica tutte le pagine annuncio Suno trovate, salta i file esistenti, aggiorna il manifest.
import re, urllib.request, pathlib, json, time

# All 117 unique ad IDs from Sprites Suno library snapshot (extracted earlier)
IDS = [
"1175603345215366","1109572222100630","2364609814389011","1496785965958128","2736454290135994","1145622214764602","1136768682317831","1029752072829132","1822547452185604","1140476625549200","1140743305363908","1151263547867432","2286209238608362","1820556085873397","1645366563288041","1938246514254746","1483261263772147","3802517089886855","1653424989865086","1457269683283029","1127756243391751","1700568161585527","1781081939668902","1191681020096861","1151332570775836","29500406336284183","2076175932917481","1537745538405548","2301246710435533","1617578479673370","30246145788402567","1946793046753623","1148902097521510","1714705680013069","1887214145626722","1879066026420394","29214216208245658","1147497344538323","2212214899365691","2067034980921991",
# remaining pulled from tool output by script below
]

# Load full list from saved tool output to be exact
tool_out = pathlib.Path(r"C:\Users\Admin\.local\share\opencode\tool-output\tool_2b3f618130010P3fs0hd56u2Ip")
if tool_out.exists():
    t = tool_out.read_text("utf-8","ignore")
    found = re.findall(r'/suno-ads/ad/(\d+)', t)
    # unique, preserve order
    seen=set(); ordered=[]
    for x in found:
        if x not in seen:
            seen.add(x); ordered.append(x)
    if ordered:
        IDS = ordered

out = pathlib.Path.home() / "Desktop" / "Suno-Ads"
out.mkdir(parents=True, exist_ok=True)
manifest_path = out / "manifest.json"
manifest = []
if manifest_path.exists():
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        manifest = []
by_id = {m.get("id"): m for m in manifest if isinstance(m, dict)}

new_manifest = []
downloaded = 0
skipped = 0
no_mp4 = 0
errors = 0

for i, aid in enumerate(IDS, 1):
    prev = by_id.get(aid)
    if prev and prev.get("status") in ("downloaded","exists") and prev.get("path") and pathlib.Path(prev["path"]).exists():
        print(i, aid, "SKIP", pathlib.Path(prev["path"]).name[:60])
        new_manifest.append(prev)
        skipped += 1
        continue
    row = {"id": aid, "status": None}
    url = f"https://www.sprites.ai/suno-ads/ad/{aid}"
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        html = urllib.request.urlopen(req, timeout=25).read().decode('utf-8','ignore')
        m = re.search(r'"contentUrl"\s*:\s*"(https://[^"]+\.mp4[^"]*)"', html)
        title_m = re.search(r'"name"\s*:\s*"([^"]+)"', html)
        title = title_m.group(1) if title_m else aid
        row["title"] = title
        if not m:
            row["status"] = "no_mp4"
            print(i, aid, "NO_MP4", title[:60])
            no_mp4 += 1
            new_manifest.append(row)
            continue
        mp4 = m.group(1).replace('\\u0026','&')
        row["mp4"] = mp4
        safe = re.sub(r'[^A-Za-z0-9._ -]+','_', title)[:80].strip() or aid
        dest = out / f"{aid}-{safe}.mp4"
        if dest.exists() and dest.stat().st_size > 100000:
            row["status"] = "exists"
            row["path"] = str(dest)
            row["size"] = dest.stat().st_size
            print(i, aid, "EXISTS", dest.name[:60])
            skipped += 1
            new_manifest.append(row)
            continue
        req2 = urllib.request.Request(mp4, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req2, timeout=60) as r, open(dest,'wb') as f:
            f.write(r.read())
        row["status"] = "downloaded"
        row["path"] = str(dest)
        row["size"] = dest.stat().st_size
        print(i, aid, "OK", round(dest.stat().st_size/1024/1024,2), "MB", dest.name[:60])
        downloaded += 1
    except Exception as e:
        row["status"] = "error"
        row["error"] = str(e)[:200]
        print(i, aid, "ERR", str(e)[:160])
        errors += 1
    new_manifest.append(row)
    # save progress periodically
    if i % 10 == 0:
        manifest_path.write_text(json.dumps(new_manifest, indent=2), encoding="utf-8")
    time.sleep(0.3)

manifest_path.write_text(json.dumps(new_manifest, indent=2), encoding="utf-8")
all_files = [m for m in new_manifest if m.get("status") in ("downloaded","exists")]
total_mb = round(sum(m.get("size",0) for m in all_files)/1024/1024,2)
print("DONE downloaded=",downloaded,"skipped=",skipped,"no_mp4=",no_mp4,"errors=",errors)
print("TOTAL_FILES", len(all_files), "TOTAL_MB", total_mb)
print("MANIFEST", str(manifest_path))
