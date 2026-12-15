import re
from collections import Counter
STOP=set("the a an and or of to in is are for on with as by at from this that it be".split())
def extractive_summary(text, max_sentences=3):
    sentences=[s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    if len(sentences)<=max_sentences: return " ".join(sentences)
    words=[w.lower() for w in re.findall(r"[a-zA-Z]{3,}", text) if w.lower() not in STOP]
    freq=Counter(words)
    scored=sorted(sentences, key=lambda s: sum(freq[w.lower()] for w in re.findall(r"[a-zA-Z]{3,}", s)), reverse=True)
    chosen=[s for s in sentences if s in scored[:max_sentences]]
    return " ".join(chosen)
class Summarizer:
    def summarize(self, item):
        return extractive_summary(item.transcript) if item.transcript else ""
