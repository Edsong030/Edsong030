"""Gera um site por lead em site/<slug>/index.html e a página índice site/index.html.
Uso: python3 gerar.py   (lê dados.json e template.html)"""
import json, html, os, urllib.parse

D = json.load(open("dados.json", encoding="utf-8"))
T = open("template.html", encoding="utf-8").read()
e = html.escape

WA = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1s-.5-.1-.7.1-.8 1-1 1.2-.4.2-.7.1a8.2 8.2 0 0 1-4-3.5c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c1.9.8 2.7.9 3.6.7a3.1 3.1 0 0 0 2-1.4 2.5 2.5 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.9 17.8L.2 24l6.4-1.7A11.8 11.8 0 0 0 24 12a11.7 11.7 0 0 0-3.6-8.4z"/></svg>'
TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
DENTE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5.5C10.5 4 8.6 3.3 6.8 3.6 4.4 4 3 6.2 3.2 8.8c.2 2.4 1.3 4 1.9 6.3.6 2.5.8 5.6 2.6 5.8 1.7.2 2-3.7 2.6-5.3.3-.9.9-1.4 1.7-1.4s1.4.5 1.7 1.4c.6 1.6.9 5.5 2.6 5.3 1.8-.2 2-3.3 2.6-5.8.6-2.3 1.7-3.9 1.9-6.3.2-2.6-1.2-4.8-3.6-5.2-1.8-.3-3.7.4-5.2 1.9z"/></svg>'

DESC = {
 "Implantes dentários": "Reposição de dentes perdidos com planejamento cuidadoso.", "Implantes": "Reposição de dentes perdidos com planejamento cuidadoso.",
 "Lentes de contato dental": "Lâminas finas que harmonizam cor e formato do sorriso.",
 "Clareamento": "Dentes mais claros com acompanhamento profissional.",
 "Ortodontia e alinhadores": "Aparelho fixo ou alinhadores para alinhar os dentes.", "Ortodontia": "Correção do alinhamento dos dentes e da mordida.",
 "Clínico geral": "Consultas, restaurações e cuidado do dia a dia.",
 "Tratamento de canal": "Tratamento para salvar o dente e aliviar a dor.",
 "Próteses": "Próteses fixas e removíveis para devolver a função.", "Próteses removíveis": "Soluções removíveis confortáveis e bem adaptadas.",
 "Limpeza e prevenção": "Limpeza profissional e orientação de higiene.",
 "Facetas em resina": "Ajustes de forma e cor com resina de alta qualidade.",
 "Harmonia do sorriso": "Planejamento estético do sorriso como um todo.",
 "Prótese sobre implante": "Dentes fixos sobre implantes, com aparência natural.",
 "Enxerto ósseo": "Preparo do osso quando necessário para o implante.",
 "Odontopediatria": "Atendimento acolhedor para crianças.",
 "Aparelho fixo": "Ortodontia tradicional com acompanhamento mensal.",
 "Alinhadores invisíveis": "Alinhadores transparentes e removíveis.",
 "Ortodontia infantil": "Acompanhamento do crescimento e da mordida da criança.",
 "Contenção": "Mantém o resultado depois da ortodontia.",
 "Primeira consulta do bebê": "Orientação desde os primeiros dentinhos.",
 "Prevenção e flúor": "Aplicação de flúor e cuidado preventivo.",
 "Selantes": "Proteção extra para os dentes de trás.",
 "Restaurações infantis": "Tratamento de cáries com conforto para a criança.",
 "Orientação aos pais": "Dicas de escovação, alimentação e hábitos.",
 "Extrações": "Extrações com técnica e cuidado com o pós-operatório.",
 "Periodontia": "Tratamento da gengiva e da sustentação dos dentes.",
}

def ph(rotulo, foto=None):
    img = f'<img src="{e(foto)}" alt="{e(rotulo)}">' if foto else ""
    return f'<div class="ph">{DENTE}<span>{e(rotulo)}</span>{img}</div>'

def site(l):
    t = l["tema"]
    nome = l["nome"]
    msg = f"Olá! Vi o site da {nome} e gostaria de agendar uma avaliação."
    if l["whatsapp"]:
        cta_link = f"https://wa.me/{l['whatsapp']}?text={urllib.parse.quote(msg)}"
        icone, cta, curto = WA, "Agendar avaliação pelo WhatsApp", "Agendar"
        wa_float = f'<a class="wa-float" href="{cta_link}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA}</a>'
    else:
        dig = "".join(c for c in l["telefone"] if c.isdigit())
        cta_link = f"tel:+55{dig}"
        icone, cta, curto, wa_float = TEL, f"Ligar e agendar: {l['telefone']}", "Ligar", ""
    fotos = l.get("fotos") or []
    foto = lambda i: fotos[i] if i < len(fotos) else None
    h1 = e(l["hero"])
    # destaca as 2 últimas palavras do título
    p = h1.rsplit(" ", 2)
    if len(p) == 3:
        h1 = f"{p[0]} <em>{p[1]} {p[2]}</em>"
    cards = "".join(f'<div class="card"><div class="ic">{DENTE}</div><h3>{e(x)}</h3><p>{e(DESC.get(x, "Atendimento com avaliação individual."))}</p></div>' for x in l["tratamentos"])
    deps = "".join(f'<div class="dep"><span class="stars">★★★★★</span><p>“{e(d["texto"])}”</p><div class="q"><span class="av">{e(d["nome"][0])}</span><span>{e(d["nome"])}<br><span class="g">Avaliação no Google</span></span></div></div>' for d in l["depoimentos"])
    conv = ""
    if l["convenios"]:
        conv = '<h3 style="margin-top:26px;font-size:1.05rem">Convênios atendidos</h3><div class="conv">' + "".join(f"<span>{e(c)}</span>" for c in l["convenios"]) + "</div>"
    cit = max(l["depoimentos"], key=lambda d: len(d["texto"]))
    rep = {
        "NOME": e(nome), "BAIRRO": e(l["bairro"]), "CIDADE": e(l["cidade"]), "NOTA": str(l["nota"]).replace(".", ","),
        "AVALIACOES": str(l["avaliacoes"]), "TRATAMENTOS_TXT": e(", ".join(l["tratamentos"][:3]).lower()),
        "COR": t["cor"], "DESTAQUE": t["destaque"], "FUNDO": t["fundo"], "TEXTO": t["texto"],
        "FONTE_TITULO": t["fonte_titulo"], "FONTE_TEXTO": t["fonte_texto"],
        "FONTE_TITULO_URL": t["fonte_titulo"].replace(" ", "+"), "FONTE_TEXTO_URL": t["fonte_texto"].replace(" ", "+"),
        "LAYOUT": t["layout"], "HERO_H1": h1,
        "HERO_LEAD": e(f"{l['tratamentos'][0]}, {l['tratamentos'][1].lower()} e {l['tratamentos'][2].lower()} com atendimento próximo e explicação clara em cada etapa. Atendemos em {l['bairro']}, {l['cidade']}."),
        "CTA_LINK": e(cta_link), "CTA": e(cta), "CTA_CURTO": curto, "ICONE_CTA": icone,
        "FOTO_HERO": ph("Foto real do consultório entra aqui", foto(0)),
        "FOTOS_ESTRUTURA": ph("Recepção", foto(1)) + ph("Consultório", foto(2)) + ph("Equipamentos", foto(3)) + ph("Sala de espera", foto(4)) + ph("Fachada", foto(5)),
        "FOTO_SOBRE": ph(f"Retrato: {l['saudacao']}", foto(6)),
        "PROFISSIONAL": e(l["profissional"]), "CRO": e(l["cro"] or "CRO-BA ______ (confirmar com a clínica)"),
        "CONVENIOS": conv, "CARDS": cards, "DEPOIMENTOS": deps,
        "CITACAO": e(cit["texto"]), "CITACAO_AUTOR": e(cit["nome"]),
        "FINAL_TXT": e(f"Atendemos em {l['bairro']}, {l['cidade']}. {l['horario']}."),
        "ENDERECO": e(l["endereco"]), "TELEFONE": e(l["telefone"]), "INSTAGRAM": e(l["instagram"]),
        "HORARIO": e(l["horario"]), "MAPA_Q": urllib.parse.quote(l["endereco"]), "WA_FLOAT": wa_float,
    }
    out = T
    for k, v in rep.items():
        out = out.replace("{{" + k + "}}", v)
    assert "{{" not in out, [x for x in out.split("{{")[1:]][:1]
    return out

os.makedirs("site", exist_ok=True)
for l in D["leads"]:
    os.makedirs(f"site/{l['slug']}", exist_ok=True)
    open(f"site/{l['slug']}/index.html", "w", encoding="utf-8").write(site(l))

cards = "".join(f'''<a class="c" href="{l['slug']}/" style="--c:{l['tema']['cor']}">
<div class="top">{DENTE}</div><div class="b"><h3>{e(l['nome'])}</h3><p>{e(l['bairro'])} · {e(l['tratamentos'][0])}</p>
<span>★ {str(l['nota']).replace('.', ',')} · {l['avaliacoes']} avaliações</span></div></a>''' for l in D["leads"])
idx = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dentistas em {e(D['cidade'])} · Sites de demonstração InovaSix</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}body{{font-family:Inter,system-ui,sans-serif;background:#f6f7f9;color:#0f172a;padding:56px 22px}}
.w{{max-width:1100px;margin:0 auto}}h1{{font-size:2.2rem;margin-bottom:8px}}.sub{{opacity:.65;margin-bottom:34px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px}}
.c{{background:#fff;border-radius:18px;overflow:hidden;text-decoration:none;color:inherit;border:1px solid #e5e7eb;transition:transform .2s}}.c:hover{{transform:translateY(-4px)}}
.top{{height:120px;background:linear-gradient(135deg,var(--c),color-mix(in srgb,var(--c) 55%,#fff));display:flex;align-items:center;justify-content:center;color:#fff}}.top svg{{width:46px;height:46px;opacity:.8}}
.b{{padding:16px 18px}}.b h3{{font-size:1.02rem;margin-bottom:4px}}.b p{{font-size:.87rem;opacity:.7}}.b span{{display:block;margin-top:10px;font-size:.82rem;color:#b45309;font-weight:600}}
footer{{margin-top:44px;font-size:.82rem;opacity:.55}}</style></head><body><div class="w">
<h1>Dentistas em {e(D['cidade'])}</h1><p class="sub">{len(D['leads'])} sites de demonstração · InovaSix</p>
<div class="g">{cards}</div><footer>Sites de demonstração criados pela InovaSix</footer></div></body></html>'''
open("site/index.html", "w", encoding="utf-8").write(idx)
print("Gerados:", len(D["leads"]), "sites + site/index.html")
