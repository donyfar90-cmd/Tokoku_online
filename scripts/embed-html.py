"""Tanam web pelanggan + admin + ikon ke worker.js agar Worker bisa dipasang tanpa folder assets.
Jalankan setiap kali www_customer/index.html atau www_admin/index.html berubah:  python3 scripts/embed-html.py"""
import json, base64, re
def js(s): return json.dumps(s, ensure_ascii=False).replace('</', '<\\/')
cust = open('www_customer/index.html', encoding='utf-8').read()
admin = open('www_admin/index.html', encoding='utf-8').read()
icon = base64.b64encode(open('www_customer/icon-192.png', 'rb').read()).decode()
block = ("// <<EMBED_START>>\n"
         f"const CUSTOMER_HTML = {js(cust)};\n"
         f"const ADMIN_HTML = {js(admin)};\n"
         f"const ICON_B64 = {json.dumps(icon)};\n"
         "// <<EMBED_END>>")
s = open('worker.js', encoding='utf-8').read()
s = re.sub(r'// <<EMBED_START>>.*?// <<EMBED_END>>', lambda m: block, s, flags=re.S)
open('worker.js', 'w', encoding='utf-8').write(s)
print('embedded customer', len(cust), 'admin', len(admin))
