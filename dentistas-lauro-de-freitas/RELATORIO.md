# Rodada de TESTE · 10 dentistas em Lauro de Freitas

> **Atenção: dados fictícios.** Esta sessão roda na nuvem e não consegue abrir o Google Maps. Por isso as 14 clínicas, os telefones (71) 90000-00XX, os nomes de profissionais e as avaliações foram inventados para testar o fluxo. Nada disso existe. **Não envie mensagens a partir desta rodada.**

Configuração usada: nota mínima 4.5, quantidade 10, sem site de referência (modelo novo criado do zero).

## 1. Quem entrou

| # | Clínica | Bairro | Nota | Avaliações | Especialidade principal | Canal recomendado |
|---|---|---|---|---|---|---|
| 1 | Clínica Sorriso Vilas | Vilas do Atlântico | 4,9 | 214 | Implantes e lentes | WhatsApp |
| 2 | Odonto Ipitanga | Ipitanga | 4,8 | 167 | Clínico geral e convênios | WhatsApp |
| 3 | Dra. Helena Prado Odontologia | Centro | 5,0 | 142 | Estética dental | WhatsApp |
| 4 | Implante Buraquinho | Buraquinho | 4,7 | 128 | Implantes | WhatsApp |
| 5 | Clínica Odontológica Portão | Portão | 4,8 | 96 | Clínico geral | **Instagram do dono / visita (telefone fixo)** |
| 6 | Dr. Marcos Lima Ortodontia | Pitangueiras | 4,9 | 88 | Ortodontia | WhatsApp |
| 7 | Sorriso Kids Odontopediatria | Recreio Ipitanga | 5,0 | 74 | Odontopediatria | WhatsApp |
| 8 | Estúdio Dental Jardim Aeroporto | Jardim Aeroporto | 4,8 | 61 | Estética dental | WhatsApp |
| 9 | Odonto Itinga Família | Itinga | 4,6 | 53 | Clínico geral e convênios | WhatsApp |
| 10 | Clínica Atlântica Odontologia | Vilas do Atlântico | 4,9 | 47 | Implantes e ortodontia | WhatsApp |

## 2. Quem ficou de fora e por quê

| Clínica | Motivo |
|---|---|
| OdontoCompany Lauro de Freitas | Franquia |
| Clínica Dente Bonito | Já tem site próprio |
| Odonto Stella Maris | Fica em Salvador, fora da cidade |
| Consultório Dr. Paulo | Nota 4,2, abaixo de 4,5 |

## 3. O que cada site tem

- Cores, fontes e três modelos de topo diferentes (foto ao lado, centralizado ou fundo colorido), variando de clínica para clínica.
- Topo com título próprio, nota do Google em destaque e botão "Agendar avaliação pelo WhatsApp" (wa.me com mensagem pronta). A clínica com telefone fixo recebe o botão "Ligar e agendar".
- Tratamentos (5 cards), estrutura do consultório, sobre o profissional com espaço para o CRO, convênios (quando há), como funciona (01-02-03), 3 avaliações, citação, chamada final, rodapé com endereço, horário, Instagram e mapa.
- Botão flutuante do WhatsApp, versão de celular testada e rodapé "Site de demonstração criado pela InovaSix".
- Sem antes/depois, sem preço, sem promessa de resultado e sem "o melhor da cidade" (regras do CFO).

## 4. Pontos de atenção

- **Fotos:** os sites têm espaços marcados "foto real entra aqui". Numa rodada real eles recebem as fotos do Google Maps. Ao fechar, peça as fotos à clínica.
- **CRO:** não aparece no perfil, então ficou "CRO-BA ______ (confirmar com a clínica)".
- **Clínica Odontológica Portão:** só tem telefone fixo. Abordar pelo Instagram do dono ou com visita.
- **Sorriso Kids:** no site de criança, nada de fotos de pacientes.
- **A skill frontend-design não estava disponível nesta sessão.** O modelo foi desenhado sem ela.

## 5. Arquivos

| Arquivo | Para que serve |
|---|---|
| `site/index.html` | Página índice com os 10 cards |
| `site/<slug>/index.html` | Um site por clínica |
| `abordagem-whatsapp.html` | Uso interno: status, mensagens A/B, follow-up, roteiro e objeções. **Não publicar** |
| `sheet.jpg` | Topo de todos os sites (computador e celular) |
| `dentistas-lauro-de-freitas-site.zip` | Pacote da pasta `site/` |
| `leads_raw.json` → `filtrar.py` → `filtro.json` | Busca bruta e filtro (passo 3) |
| `montar_dados.py` → `dados.json` | Detalhes de cada lead (passo 5) |
| `template.html` + `gerar.py` | Modelo e gerador dos sites (reaproveitável) |
| `abordagem_template.html` + `gerar_abordagem.py` | Gerador da página de abordagem |

**Vercel:** nada foi publicado (a regra é publicar só depois que o cliente fecha).

## 6. Como reaproveitar numa rodada real

1. Substituir `leads_raw.json` pelo resultado real do Google Maps.
2. `python3 filtrar.py "Lauro de Freitas" 4.5 10`
3. Preencher `dados.json` com avaliações, fotos (campo `fotos`) e CRO reais.
4. `python3 gerar.py` e `python3 gerar_abordagem.py`
