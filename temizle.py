#!/usr/bin/env python3
"""Abonelik dosyalarını yerinde temizler: python temizle.py configs.txt configs_*.txt
Düz metin ve base64 dosyaların ikisini de okur, biçimi korur."""
import base64, re, sys

PROXY = re.compile(r"(vmess|vless|trojan|ss|ssr|hy2|hysteria2|tuic)://")


def temizle(yol):
    ham = open(yol, encoding="utf-8", errors="ignore").read()
    b64 = "://" not in ham
    if b64:
        sikisik = "".join(ham.split())
        ham = base64.b64decode(sikisik + "=" * (-len(sikisik) % 4)).decode("utf-8", "ignore")

    gorulen, sonuc, duzeltilen, atilan = set(), [], 0, 0
    for satir in ham.splitlines():
        if not PROXY.match(satir.strip()):
            sonuc.append(satir)  # başlık ve yorum satırlarına dokunma
            continue
        govde, ayrac, ad = satir.strip().partition("#")
        yeni = re.sub(r"&(?:amp;|amp%3B)+", "&", govde)
        yeni = re.sub(r"%3B(security|encryption|host|type|sni)%3D", r"&\1=", yeni)
        duzeltilen += yeni != govde
        if yeni in gorulen:
            atilan += 1
            continue
        gorulen.add(yeni)
        sonuc.append(yeni + ayrac + ad)

    metin = "\n".join(sonuc) + "\n"
    if b64:
        metin = base64.b64encode(metin.encode()).decode()
    open(yol, "w", encoding="utf-8").write(metin)
    print(f"{yol}: düzeltilen {duzeltilen}, atılan tekrar {atilan}, kalan {len(gorulen)}")


for dosya in sys.argv[1:]:
    temizle(dosya)
