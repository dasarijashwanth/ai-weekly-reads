import json, hashlib
from pathlib import Path
from .models import Item
def load_sources(path="config/sources.json"):
    data=json.loads(Path(path).read_text())
    return [s for s in data.get("sources",[]) if s.get("enabled")]
def load_inbox(path="inbox/links.txt"):
    p=Path(path)
    if not p.exists(): return []
    return [l.strip() for l in p.read_text().splitlines() if l.strip() and not l.startswith("#")]
def make_id(url): return hashlib.sha256(url.encode()).hexdigest()[:12]
def dedupe(items):
    seen=set(); out=[]
    for i in items:
        if i.id in seen: continue
        seen.add(i.id); out.append(i)
    return out
def discover(sources=None, inbox=None):
    items=[]
    for url in (inbox or []):
        items.append(Item(id=make_id(url), title=url, source="inbox", url=url))
    return dedupe(items)
