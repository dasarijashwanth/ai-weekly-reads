from pathlib import Path
def cache_path(item_id, base="knowledge_base/raw"):
    return Path(base)/f"{item_id}.txt"
def get_transcript(item, base="knowledge_base/raw"):
    p=cache_path(item.id, base)
    if p.exists(): return p.read_text()
    return item.transcript or ""
def save_transcript(item, text, base="knowledge_base/raw"):
    p=cache_path(item.id, base); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text); return p
