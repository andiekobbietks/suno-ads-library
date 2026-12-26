# dl_suno20.py
# EN: Download the first 20 Suno ad pages (test batch) and save MP4s + manifest.
# IT: Scarica le prime 20 pagine di annunci Suno (batch di test) e salva MP4 + manifest.
import re, urllib.request, pathlib, json, time

ids = ["1175603345215366","1109572222100630","2364609814389011","1496785965958128","2736454290135994","1145622214764602","1136768682317831","1029752072829132","1822547452185604","1140476625549200","1140743305363908","1151263547867432","2286209238608362","1820556085873397","1645366563288041","1938246514254746","1483261263772147","3802517089886855","1653424989865086","1457269683283029"]
out = pathlib.Path.home() / "Desktop" / "Suno-Ads"
out.mkdir(parents=True, exist_ok=True)
manifest = []
for i, aid in enumerate(ids, 1):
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
            manifest.append(row); continue
        mp4 = m.group(1)
        row["mp4"] = mp4
        # safe filename
        safe = re.sub(r'[^A-Za-z0-9._ -]+','_', title)[:80].strip() or aid
        dest = out / f"{aid}-{safe}.mp4"
        if dest.exists() and dest.stat().st_size > 100000:
            row["status"] = "exists"
            row["path"] = str(dest)
            row["size"] = dest.stat().st_size
            print(i, aid, "EXISTS", dest.name)
            manifest.append(row); continue
        urllib.request.urlretrieve(mp4, dest)
        row["status"] = "downloaded"
        row["path"] = str(dest)
        row["size"] = dest.stat().st_size
        print(i, aid, "OK", round(dest.stat().st_size/1024/1024,2), "MB", dest.name[:70])
    except Exception as e:
        row["status"] = "error"
        row["error"] = str(e)[:200]
        print(i, aid, "ERR", str(e)[:160])
    manifest.append(row)
    time.sleep(0.5)

manifest_path = out / "manifest.json"
manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
dl = [m for m in manifest if m.get("status") in ("downloaded","exists")]
print("DONE", len(dl), "files,", round(sum(m.get("size",0) for m in dl)/1024/1024,2), "MB")
print("MANIFEST", manifest_path)
