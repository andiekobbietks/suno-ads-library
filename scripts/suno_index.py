# suno_index.py
# EN: Fetch per-ad metadata from Sprites pages and build index.md / index.json.
# IT: Recupera i metadati di ogni annuncio dalle pagine Sprites e genera index.md / index.json.
import json, pathlib, re, urllib.request, time

ROOT = pathlib.Path(r"C:\Users\Admin\Desktop\Suno-Ads")
manifest = json.loads((ROOT/"manifest.json").read_text(encoding="utf-8"))
items = [m for m in manifest if m.get("status") in ("downloaded","exists")]

def grab(aid):
    url = f"https://www.sprites.ai/suno-ads/ad/{aid}"
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8","ignore")
    def meta(prop):
        m = re.search(rf'<meta[^>]+property="{re.escape(prop)}"[^>]+content="([^"]*)"', html, re.I)
        if m: return m.group(1).strip()
        m = re.search(rf'<meta[^>]+content="([^"]*)"[^>]+property="{re.escape(prop)}"', html, re.I)
        return m.group(1).strip() if m else ""
    title = meta("og:title") or meta("twitter:title")
    desc = meta("og:description") or meta("description")
    # try to extract "What the ad says" block text
    says = ""
    m = re.search(r'What the ad says\s*</[^>]+>\s*<[^>]+>(.*?)</div>', html, re.I|re.S)
    if m:
        says = re.sub('<[^<]+?>',' ', m.group(1))
        says = re.sub(r'\s+',' ', says).strip()
    # fallback: look for transcript-like paragraph
    if not says:
        m = re.search(r'(?:Ad copy|Transcript|What the ad says)[\s\S]{0,200}?<p[^>]*>(.*?)</p>', html, re.I|re.S)
        if m:
            says = re.sub('<[^<]+?>',' ', m.group(1))
            says = re.sub(r'\s+',' ', says).strip()
    # format/started/status from page text
    fmt = ""
    m = re.search(r'"format"\s*:\s*"([^"]+)"', html)
    if m: fmt = m.group(1)
    started = ""
    m = re.search(r'"startDate"\s*:\s*"([^"]+)"', html)
    if m: started = m.group(1)
    status = ""
    m = re.search(r'"isActive"\s*:\s*(true|false)', html)
    if m: status = "Running" if m.group(1)=="true" else "Inactive"
    # library id link
    lib = f"https://www.facebook.com/ads/library/?id={aid}"
    # clean title
    title = re.sub(r'\s*\|\s*Sprites.*$','', title).strip()
    return {"id":aid, "title":title, "desc":desc[:300], "says":says[:500], "format":fmt, "started":started, "status":status, "lib":lib, "page":url}

rows=[]
for i,it in enumerate(items,1):
    aid = it["id"]
    try:
        r = grab(aid)
        # attach local file
        r["file"] = it.get("path","")
        r["size_mb"] = round((it.get("size") or 0)/1024/1024,2)
        rows.append(r)
        print(i, aid, "OK", r["title"][:70])
    except Exception as e:
        rows.append({"id":aid, "title":"(fetch failed)", "desc":"", "says":"", "format":"", "started":"", "status":"", "lib":f"https://www.facebook.com/ads/library/?id={aid}", "page":f"https://www.sprites.ai/suno-ads/ad/{aid}", "file":it.get("path",""), "size_mb":round((it.get("size") or 0)/1024/1024,2), "error":str(e)[:120]})
        print(i, aid, "ERR", str(e)[:120])
    time.sleep(0.2)

out = ROOT/"index.md"
lines = []
lines.append("# Suno ads downloaded (index)")
lines.append("")
lines.append(f"Total: {len(rows)} downloaded MP4s (from 117 Sprites pages checked).")
lines.append("Source: Sprites.ai Suno ad pages + Meta Ad Library links.")
lines.append("")
for r in rows:
    name = r.get("title") or r["id"]
    lines.append(f"## {name}")
    lines.append("")
    lines.append(f"- Ad ID: `{r['id']}`")
    lines.append(f"- Status/format/start (from page): {r.get('status') or '?'} / {r.get('format') or '?'} / {r.get('started') or '?'}")
    lines.append(f"- Size: {r.get('size_mb','?')} MB")
    lines.append(f"- Local file: `{r.get('file','')}`")
    lines.append(f"- Sprites page: {r.get('page')}")
    lines.append(f"- Meta Ad Library: {r.get('lib')}")
    if r.get('desc'):
        lines.append(f"- Description: {r['desc']}")
    if r.get('says'):
        lines.append(f"- Ad text/copy: {r['says']}")
    if r.get('error'):
        lines.append(f"- Note: metadata fetch error: {r['error']}")
    lines.append("")

out.write_text("\n".join(lines), encoding="utf-8")
# also save json
(ROOT/"index.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
print("WROTE", out)
print("WROTE", ROOT/"index.json")
