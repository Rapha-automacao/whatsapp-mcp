# Renderiza o QR code atual da ponte WhatsApp (whatsmeow) em PNG, a partir do bridge.log.
# Roda em loop; a pagina qr.html recarrega sozinha. Encerra quando a ponte loga com sucesso.
import re, time, os
import qrcode

LOG = r"C:\Tools\whatsapp-mcp\whatsapp-bridge\store\bridge.log"
OUT = r"C:\Tools\whatsapp-mcp\qr.png"
HTML = r"C:\Tools\whatsapp-mcp\qr.html"
ANSI = re.compile(r"\x1b\[[0-9;]*m")

def page(msg):
    open(HTML, "w", encoding="utf-8").write(
        '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="3">'
        '<title>QR WhatsApp</title><body style="margin:0;background:#fff;text-align:center;font-family:Segoe UI">'
        '<h2>Escaneie no celular: WhatsApp &gt; Dispositivos conectados &gt; Conectar</h2>'
        '<img src="qr.png?t=%d" style="width:70vmin;height:70vmin"><p>%s</p></body>' % (int(time.time()), msg))

page("aguardando o primeiro QR...")
last = None
start = time.time()
while time.time() - start < 900:
    try:
        txt = ANSI.sub("", open(LOG, encoding="utf-8", errors="ignore").read())
    except FileNotFoundError:
        time.sleep(2); continue
    if re.search(r"Successfully (paired|connected|logged in)|pair-success|Connected to WhatsApp|Successfully authenticated", txt, re.I):
        open(HTML, "w", encoding="utf-8").write('<!doctype html><meta charset="utf-8"><body style="font-family:Segoe UI;text-align:center"><h1 style="color:green">Pareado. Pode fechar.</h1></body>')
        break
    m = re.findall(r"Emitting QR code https://wa\.me/settings/linked_devices#(\S+)", txt)
    if m and m[-1] != last:
        last = m[-1]
        q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
        q.add_data(last); q.make(fit=True)
        q.make_image().save(OUT + ".tmp.png")
        os.replace(OUT + ".tmp.png", OUT)
        page("QR gerado %s (troca a cada ~20 s)" % time.strftime("%H:%M:%S"))
    time.sleep(2)
