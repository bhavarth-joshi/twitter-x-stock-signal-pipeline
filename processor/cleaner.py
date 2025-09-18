import re
import ftfy
import unicodedata

URL_RE = re.compile(r"https?://\S+", flags=re.IGNORECASE)

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = ftfy.fix_text(text)
    text = unicodedata.normalize("NFC", text)
    text = URL_RE.sub("", text)
    text = text.replace('\n', ' ').strip()
    return re.sub(r"\s+", " ", text)
