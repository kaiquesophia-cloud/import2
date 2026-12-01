# uso: gerar.py <link-de-avaliacao|EXEMPLO> <pasta_saida> — gera cartão A6 (PDF + PNG) com QR Code
import sys,base64,io,os,subprocess,qrcode
link,out=sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); os.makedirs(out,exist_ok=True)
q=qrcode.QRCode(border=1,box_size=12,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(link if link!='EXEMPLO' else 'https://andaimaq.com.br/'); q.make()
b=io.BytesIO(); q.make_image(fill_color='#111',back_color='white').save(b,'PNG'); qr=base64.b64encode(b.getvalue()).decode()
logo=base64.b64encode(open(os.path.join(D,'logo-andaimaq.png'),'rb').read()).decode()
ex='<div class="ex"><span>EXEMPLO</span></div>' if link=='EXEMPLO' else ''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:105mm 148mm;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Arial,Helvetica,sans-serif}}
.c{{width:105mm;height:148mm;background:#141414;color:#fff;padding:9mm 8mm;display:flex;flex-direction:column;align-items:center;text-align:center;position:relative;overflow:hidden}}
.c:before{{content:"";position:absolute;left:0;right:0;top:0;height:3mm;background:#FF9C00}}
.logo{{width:52mm;margin-top:2mm}}
h1{{font-size:21pt;line-height:1.15;margin:7mm 0 2mm}} h1 span{{color:#FF9C00}}
p{{font-size:10.5pt;line-height:1.4;color:#ddd;margin:0 0 5mm}}
.qr{{background:#fff;border-radius:4mm;padding:3mm;position:relative}} .qr img{{width:44mm;height:44mm;display:block}}
.ex{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:16pt;color:#c00;}} .ex span{{background:rgba(255,255,255,.9);padding:1mm 3mm;transform:rotate(-20deg)}}
.stars{{color:#FF9C00;font-size:17pt;letter-spacing:2mm;margin:4mm 0 2mm}}
.s{{font-size:9.5pt;color:#ccc;line-height:1.45}} .s b{{color:#fff}}
.f{{margin-top:auto;font-size:9pt;color:#aaa;border-top:1px solid #333;padding-top:3mm;width:100%}} .f b{{color:#FF9C00}}
</style></head><body><div class="c">
<img class="logo" src="data:image/png;base64,{logo}">
<h1>Conte como foi<br>no <span>Google</span></h1>
<p>Sua avaliação ajuda outras obras a encontrar a Andaimaq. Leva menos de 1 minuto.</p>
<div class="qr"><img src="data:image/png;base64,{qr}">{ex}</div>
<div class="stars">★★★★★</div>
<div class="s"><b>Aponte a câmera do celular</b> para o código<br>e diga qual equipamento alugou e o bairro da obra.</div>
<div class="f">Andaime · Escora · Betoneira · Martelete<br><b>WhatsApp (11) 94480-8667</b> · andaimaq.com.br</div>
</div></body></html>'''
open(f'{out}/cartao.html','w').write(html)
js=f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:397,height:559}},deviceScaleFactor:3}});
await p.goto('file://{os.path.abspath(out)}/cartao.html');await p.pdf({{path:'{out}/cartao-avaliacao-andaimaq.pdf',width:'105mm',height:'148mm',printBackground:true}});
await p.screenshot({{path:'{out}/cartao-avaliacao-andaimaq.png'}});await b.close();}})();'''
open(f'{out}/r.cjs','w').write(js); subprocess.run(['node',f'{out}/r.cjs'],check=True); print('ok')
