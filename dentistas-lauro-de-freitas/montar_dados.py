"""Passo 5 (versão de teste): junta filtro.json com os detalhes de cada clínica -> dados.json.
Numa rodada real os detalhes vêm do Maps/Instagram. Aqui são FICTÍCIOS."""
import json, re, unicodedata

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

# temas: cor principal, cor de destaque, fundo, texto, fonte títulos, fonte texto, layout
TEMAS = [
    ("#0f6e8c", "#c9a24a", "#f6fbfc", "#12313b", "Playfair Display", "Inter", "split"),
    ("#1d4ed8", "#38bdf8", "#f5f8ff", "#0f1b3d", "Manrope", "Manrope", "centro"),
    ("#2a7f74", "#d4af6a", "#fbf9f5", "#1f2d2a", "Cormorant Garamond", "Lato", "split"),
    ("#0b3a5b", "#2bb3a3", "#f3f7f9", "#0b2233", "Sora", "Inter", "cheio"),
    ("#0e7490", "#f59e0b", "#f7fbfc", "#123", "Nunito Sans", "Nunito Sans", "centro"),
    ("#334155", "#14b8a6", "#f8fafc", "#0f172a", "DM Serif Display", "DM Sans", "split"),
    ("#0891b2", "#f472b6", "#f0fbff", "#0c2d3a", "Baloo 2", "Nunito", "cheio"),
    ("#111827", "#c8a96a", "#faf8f4", "#111827", "Libre Baskerville", "Work Sans", "split"),
    ("#15803d", "#0ea5e9", "#f6fbf7", "#10291a", "Poppins", "Poppins", "centro"),
    ("#155e75", "#e0b45c", "#f5fafb", "#0d2a33", "Fraunces", "Outfit", "cheio"),
]

DET = {
 "Clínica Sorriso Vilas": dict(saudacao="Dra. Camila", profissional="Dra. Camila Rocha (nome fictício)", ig="@sorrisovilas.exemplo",
   trat=["Implantes dentários","Lentes de contato dental","Clareamento","Ortodontia e alinhadores","Clínico geral"],
   hero="Seu sorriso em boas mãos, pertinho da praia de Vilas", convenios=[],
   dep=[("Juliana","Atendimento impecável do começo ao fim. A Dra. explica tudo com calma e o consultório é muito confortável."),
        ("Ricardo","Fiz meu implante aqui e fui muito bem tratado. Equipe pontual e atenciosa."),
        ("Patrícia","Clínica linda, limpinha e com profissionais que passam muita segurança.")]),
 "Odonto Ipitanga": dict(saudacao="Dr. Rafael", profissional="Dr. Rafael Souza (nome fictício)", ig="@odontoipitanga.exemplo",
   trat=["Clínico geral","Ortodontia","Tratamento de canal","Próteses","Limpeza e prevenção"],
   hero="Cuidado completo para o sorriso da sua família", convenios=["Bradesco Dental","Amil Dental","SulAmérica"],
   dep=[("Fernanda","Atendem rápido, explicam o tratamento e respeitam o horário marcado."),
        ("Carlos","Fiz canal sem dor nenhuma. Recomendo demais."),
        ("Aline","Levo a família toda. Recepção muito educada.")]),
 "Dra. Helena Prado Odontologia": dict(saudacao="Dra. Helena", profissional="Dra. Helena Prado (nome fictício)", ig="@drahelena.exemplo",
   trat=["Lentes de contato dental","Facetas em resina","Clareamento","Harmonia do sorriso","Clínico geral"],
   hero="Odontologia estética com atenção a cada detalhe", convenios=[],
   dep=[("Marina","A Dra. Helena é extremamente cuidadosa e detalhista. Me senti acolhida em todas as consultas."),
        ("Bruno","Profissional excelente, explica cada etapa e tem muita paciência."),
        ("Luíza","Consultório aconchegante e atendimento personalizado de verdade.")]),
 "Implante Buraquinho": dict(saudacao="Dr. André", profissional="Dr. André Menezes (nome fictício)", ig="@implanteburaquinho.exemplo",
   trat=["Implantes dentários","Prótese sobre implante","Enxerto ósseo","Próteses removíveis","Clínico geral"],
   hero="Volte a sorrir e mastigar com confiança", convenios=[],
   dep=[("Sérgio","Equipe muito profissional. Me passaram segurança em todo o tratamento de implante."),
        ("Regina","Fui muito bem atendida, tudo explicado com clareza."),
        ("Tiago","Estrutura moderna e atendimento humano.")]),
 "Clínica Odontológica Portão": dict(saudacao="Dra. Beatriz", profissional="Dra. Beatriz Nunes (nome fictício)", ig="@odontoportao.exemplo",
   trat=["Clínico geral","Ortodontia","Odontopediatria","Clareamento","Próteses"],
   hero="Atendimento odontológico de confiança no Portão", convenios=["Odontoprev","Hapvida"],
   dep=[("Daniela","Atendimento ótimo, minha filha perdeu o medo de dentista."),
        ("Márcio","Clínica organizada e com bons profissionais."),
        ("Lúcia","Sempre consigo horário rápido. Gosto muito.")]),
 "Dr. Marcos Lima Ortodontia": dict(saudacao="Dr. Marcos", profissional="Dr. Marcos Lima (nome fictício)", ig="@drmarcoslima.exemplo",
   trat=["Aparelho fixo","Alinhadores invisíveis","Ortodontia infantil","Contenção","Clínico geral"],
   hero="Dentes alinhados, com acompanhamento de perto", convenios=[],
   dep=[("Gabriela","Tratamento com alinhadores muito bem acompanhado. O Dr. Marcos é super atencioso."),
        ("Pedro","Meu filho adora vir às consultas. Equipe paciente e simpática."),
        ("Renata","Sempre pontual e muito claro nas explicações.")]),
 "Sorriso Kids Odontopediatria": dict(saudacao="Dra. Larissa", profissional="Dra. Larissa Campos (nome fictício)", ig="@sorrisokids.exemplo",
   trat=["Primeira consulta do bebê","Prevenção e flúor","Selantes","Restaurações infantis","Orientação aos pais"],
   hero="Dentista que criança gosta de visitar", convenios=[],
   dep=[("Vanessa","Minha filha saiu da consulta pedindo para voltar! Ambiente lúdico e muito carinho."),
        ("Rodrigo","Paciência enorme com meu filho que tinha muito medo."),
        ("Cláudia","Explicam tudo para os pais com muita clareza.")]),
 "Estúdio Dental Jardim Aeroporto": dict(saudacao="Dr. Felipe", profissional="Dr. Felipe Araújo (nome fictício)", ig="@estudiodental.exemplo",
   trat=["Lentes de contato dental","Clareamento","Implantes","Ortodontia","Clínico geral"],
   hero="Estética dental com acabamento de estúdio", convenios=[],
   dep=[("Isabela","Ambiente lindo e atendimento de primeira. Recomendo muito."),
        ("Thiago","Profissional cuidadoso, tirou todas as minhas dúvidas."),
        ("Carla","Atendimento pontual e muito educado.")]),
 "Odonto Itinga Família": dict(saudacao="Dr. Jorge", profissional="Dr. Jorge Santos (nome fictício)", ig="@odontoitinga.exemplo",
   trat=["Clínico geral","Extrações","Tratamento de canal","Próteses","Odontopediatria"],
   hero="Dentista perto de casa, para toda a família", convenios=["Uniodonto","Amil Dental"],
   dep=[("Rosana","Atendimento atencioso e preço justo. Toda minha família se trata aqui."),
        ("Anderson","Resolveram minha dor de dente no mesmo dia."),
        ("Kátia","Equipe simpática e consultório limpo.")]),
 "Clínica Atlântica Odontologia": dict(saudacao="Dra. Paula", profissional="Dra. Paula Viana (nome fictício)", ig="@clinicaatlantica.exemplo",
   trat=["Implantes","Ortodontia e alinhadores","Clareamento","Periodontia","Clínico geral"],
   hero="Odontologia moderna em Vilas do Atlântico", convenios=[],
   dep=[("Letícia","Profissionais muito competentes e atendimento super humano."),
        ("Eduardo","Gostei muito da estrutura e da explicação detalhada do tratamento."),
        ("Mônica","Atendimento excelente, me senti muito segura.")]),
}

f = json.load(open("filtro.json", encoding="utf-8"))
dados = []
for i, l in enumerate(f["entram"]):
    d = DET[l["nome"]]
    t = TEMAS[i]
    dig = re.sub(r"\D", "", l["telefone"])
    dados.append({
        "slug": slug(l["nome"]), "nome": l["nome"], "bairro": l["bairro"], "cidade": l["cidade"],
        "endereco": l["endereco"], "telefone": l["telefone"], "whatsapp": "55" + dig if l["celular"] else "",
        "celular": l["celular"], "canal": l["canal"], "horario": l["horario"], "nota": l["nota"],
        "avaliacoes": l["avaliacoes"], "instagram": d["ig"], "saudacao": d["saudacao"],
        "profissional": d["profissional"], "cro": "", "tratamentos": d["trat"], "hero": d["hero"],
        "convenios": d["convenios"], "depoimentos": [{"nome": n, "texto": x} for n, x in d["dep"]],
        "fotos": [],
        "tema": dict(zip(["cor", "destaque", "fundo", "texto", "fonte_titulo", "fonte_texto", "layout"], t)),
    })
json.dump({"_aviso": "DADOS FICTÍCIOS DE TESTE", "nicho": "dentistas", "cidade": "Lauro de Freitas", "leads": dados},
          open("dados.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(dados), "leads em dados.json")
