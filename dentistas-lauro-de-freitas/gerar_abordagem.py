"""Gera abordagem-whatsapp.html (uso interno, NÃO publicar) a partir de dados.json."""
import json
D = json.load(open("dados.json", encoding="utf-8"))
leads = [{k: l[k] for k in ("slug","nome","bairro","telefone","whatsapp","celular","canal","saudacao","avaliacoes","nota","instagram","depoimentos")} for l in D["leads"]]
html = open("abordagem_template.html", encoding="utf-8").read()
html = html.replace("__DADOS__", json.dumps({"nicho": "dentista", "cidade": D["cidade"], "leads": leads}, ensure_ascii=False))
open("abordagem-whatsapp.html", "w", encoding="utf-8").write(html)
print("abordagem-whatsapp.html gerado com", len(leads), "leads")
