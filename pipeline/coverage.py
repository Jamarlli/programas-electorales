"""Comprueba que cada línea de texto del PDF aparece en el Markdown. Uso: python pipeline/coverage.py <pdf> <md>"""
import sys, re, hashlib, unicodedata, pymupdf

def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', '', s)

pdf, md = sys.argv[1:3]
texto = open(md, encoding='utf-8').read()
# aviso si el Markdown dice que salió de otro PDF (sha256_pdf de su cabecera)
cab = re.search(r'^sha256_pdf:\s*"?([0-9a-f]{64})"?\s*$', texto.split('---', 2)[1] if texto.startswith('---') else '', re.M)
if cab and hashlib.sha256(open(pdf, 'rb').read()).hexdigest() != cab.group(1):
    print(f"AVISO: {pdf} no es el PDF del que salió {md} (sha256 distinto del de la cabecera)")
mdn = norm(re.sub(r'[*_#|]', ' ', texto))
missing = []
for i, page in enumerate(pymupdf.open(pdf)):
    for line in page.get_text().split('\n'):
        l = line.strip().rstrip('-')
        if len(l.split()) < 4:
            continue
        n = norm(l)
        # tolerar guiones de corte al final/principio
        if n and n not in mdn and n[:-2] not in mdn and n[2:] not in mdn:
            missing.append((i + 1, l))
print(f"{md}: {len(missing)} líneas del PDF no encontradas")
for p, l in missing:
    print(f"  p{p}: {l[:150]}")
