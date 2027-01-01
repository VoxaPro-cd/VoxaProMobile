import os, unicodedata
from google import genai
def sans_accents(t):
 return "".join(c for c in unicodedata.normalize("NFD",t or "") if unicodedata.category(c)!="Mn").lower().strip()
def contact_correspond_recherche(c,r):
 q=sans_accents(r)
 return (not q) or any(q in sans_accents(str(c.get(k,""))) for k in ("nom","numero","dernier_message"))
def analyser_commande_media(t):
 p=(t or "").strip()
 return ("video",p[7:].strip()) if p.lower().startswith("/video ") else (("photo",p[7:].strip()) if p.lower().startswith("/photo ") else ("texte",p))
def repondre_ia(p,k=None):
 c=k or os.environ.get("GEMINI_API_KEY","")
 return genai.Client(api_key=c).models.generate_content(model="gemini-omni-1.2-flash",contents=p).text if c else "Configure GEMINI_API_KEY."
