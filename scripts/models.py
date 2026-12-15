from dataclasses import dataclass, field
@dataclass
class Item:
    id: str
    title: str
    source: str
    url: str
    published: str = ""
    transcript: str = ""
    summary: str = ""
    topics: list = field(default_factory=list)










