"""Passo 3 da skill: filtra leads_raw.json e mostra quem entra e quem sai.
Uso: python3 filtrar.py [cidade] [nota_minima] [quantidade]"""
import json, re, sys

cidade = sys.argv[1] if len(sys.argv) > 1 else "Lauro de Freitas"
nota_min = float(sys.argv[2]) if len(sys.argv) > 2 else 4.5
qtd = int(sys.argv[3]) if len(sys.argv) > 3 else 10

FRANQUIAS = ["odontocompany", "sorridents", "oral sin", "odontoexcellence", "orthodontic"]
SEM_SITE = ["instagram.com", "facebook.com", "linktr.ee", "bit.ly", "wa.me", "doctoralia"]

def celular(tel):
    d = re.sub(r"\D", "", tel)
    return len(d) == 11 and d[2] == "9"

raw = json.load(open("leads_raw.json", encoding="utf-8"))["leads"]
entram, fora = [], []
for l in sorted(raw, key=lambda x: -x["avaliacoes"]):
    site = (l.get("site") or "").lower()
    if any(f in l["nome"].lower() for f in FRANQUIAS):
        fora.append((l["nome"], "franquia/rede"))
    elif site and not any(s in site for s in SEM_SITE):
        fora.append((l["nome"], f"já tem site próprio ({l['site']})"))
    elif cidade.lower() not in l["cidade"].lower():
        fora.append((l["nome"], f"fora da cidade ({l['cidade']})"))
    elif l["nota"] < nota_min:
        fora.append((l["nome"], f"nota {l['nota']} abaixo de {nota_min}"))
    else:
        l["celular"] = celular(l["telefone"])
        l["canal"] = "WhatsApp" if l["celular"] else "Instagram do dono / visita (telefone fixo)"
        entram.append(l)

extra = entram[qtd:]
entram = entram[:qtd]
for l in extra:
    fora.append((l["nome"], "passou do limite da rodada (reserva)"))

json.dump({"entram": entram, "fora": fora}, open("filtro.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"ENTRAM ({len(entram)}):")
for l in entram:
    print(f"  {l['nome']:<36} {l['nota']}  {l['avaliacoes']:>4} aval.  {l['canal']}")
print(f"FICARAM DE FORA ({len(fora)}):")
for n, m in fora:
    print(f"  {n:<36} {m}")
