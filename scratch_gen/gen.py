import re,datetime as dt
def topics(path):
    d={}
    for m in re.finditer(r'^\\topico\{(\d+)\}\{(.*?)\}\{\w+\}\s*$',open(path,encoding='utf8').read(),re.M):
        d[int(m.group(1))]=m.group(2)
    return d
E=topics('Específicos/Guia_Estudo_Conhecimento_Especifico.tex')
L=topics('Legislação/Guia_Estudo_Legislacao.tex')
P=topics('Portugues/Guia_Estudo_Portugues.tex')
M=topics('Matematica/Guia_Estudo_Matematica.tex')
assert (len(E),len(L),len(P),len(M))==(36,34,33,16)
SD=['Segunda','Terça','Quarta','Quinta','Sexta','Sábado','Domingo']
gE=[[1,2],[3,4],[5],[6,7],[8,9],[10,11],[12,13],[14,15],[16],[17,18],[19,20],[21],[22,23],[24,25],[26,27],[28,29],[30,31],[32,33],[34,35,36]]
gL=[[1,2,3],[4,5],[6,7],[8,9],[10,11,12],[13,14],[15,16,17],[18,19,20],[21,22,23],[24,25],[26,27],[28,29],[30,31],[32,33,34]]
gP=[[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15],[16,17,18],[19,20,21,22],[23,24,25],[26,27,28],[29,30,31],[32,33]]
gM=[[1,2,3],[4,5,6],[7,16,8],[9,10,14],[11,15,12],[13]]
for g,n in((gE,36),(gL,34),(gP,33),(gM,16)):
    assert sorted(sum(g,[]))==list(range(1,n+1))
rows=[] # (date, fase, disciplina, items list, foco)
plan=[]
def add(name,sig,T,groups,fase):
    for i,g in enumerate(groups,1):
        last=(i==len(groups))
        foco='Último dia da disciplina: bloco de 40 questões mistas da disciplina + caderno de erros' if last else 'Aula nova + questões do Guia + revisão de ontem'
        plan.append((fase,name,[f'{sig}{t}. {T[t]}' for t in g],foco,i,len(groups)))
add('Conhecimento Específico','T',E,gE,'1')
add('Legislação','T',L,gL,'2')
add('Língua Portuguesa','T',P,gP,'3')
add('Matemática','T',M,gM,'4')
ret=[('Conhecimento Específico',[f'T{t}. {E[t]}' for t in range(1,16)],'Blocos 1–3: direito administrativo, administração, patrimônio e orçamento (revisão ativa + 30 questões)'),
('Conhecimento Específico',[f'T{t}. {E[t]}' for t in range(16,26)],'Bloco licitações (Lei 14.133): prazos, valores, modalidades, pegadinhas (30 questões)'),
('Conhecimento Específico',[f'T{t}. {E[t]}' for t in range(26,37)],'Bloco LAI, LGPD, pessoas, documentos, informática e ética (30 questões)'),
('Legislação',[f'T{t}. {L[t]}' for t in list(range(1,10))+list(range(21,30))],'Lei Orgânica + Regimento Interno: quóruns, prazos, sessões (revisão + 30 questões)'),
('Legislação',[f'T{t}. {L[t]}' for t in list(range(10,21))+list(range(30,35))],'Estatuto (LC 8/2003) + Plano de Cargos (Lei 2.665/2023): prazos, adicionais, penalidades (revisão + 30 questões)')]
for r in ret: plan.append(('5',)+r[:1]+(r[1],r[2],0,0))
blitz={dt.date(2027,1,17):('Domingo — exceção ao descanso: Simulado 1 completo (60 questões: 35 Esp + 10 Leg + 10 Port + 5 Mat), cronometrado 4h no horário da prova (ex.: 9h–13h) + correção. Noite livre (folga).'),
dt.date(2027,1,18):'Blitz Específico I: só questões + erros de Bl. 1–3 (administrativo, administração, patrimônio, 4.320/64, empenho/liquidação/pagamento); fórmulas e esquemas.',
dt.date(2027,1,19):'Blitz Específico II: Lei 14.133 (valores, prazos, dispensa/inexigibilidade, penalidades), LAI e LGPD (prazos), redação oficial; pegadinhas.',
dt.date(2027,1,20):'Blitz Legislação: tabela de prazos e quóruns (LOM, Regimento, Estatuto, Plano de Cargos); 60 questões.',
dt.date(2027,1,21):'Blitz Português + Matemática: crase, regência, concordância, pontuação; fórmulas (% , regra de três, probabilidade, lógica); 60 questões.',
dt.date(2027,1,22):'Simulado 2 completo (60 questões, 3h, 20h–23h) + correção comentada e lista final de pegadinhas.',
dt.date(2027,1,23):'Véspera: apenas caderno de erros, tabela de prazos/quóruns e fórmulas (20h–22h). Documentos, local da prova, sono antes das 23h. Sem conteúdo novo.'}
d=dt.date(2026,11,14); end=dt.date(2027,1,23)
cal=[];it=iter(plan)
while d<=end:
    wd=SD[d.weekday()]
    if d in blitz: cal.append((d,wd,'6','Revisão Blitz',[],blitz[d]))
    elif d.weekday()==6: cal.append((d,wd,'-','Folga',[],'Descanso obrigatório (opcional: +2h de questões; ver avaliação de suficiência)'))
    else:
        f,n,items,foco,i,tot=next(it)
        lab=n if f!='5' else 'Retorno: '+n
        if f!='5': lab+=f' (dia {i}/{tot})'
        cal.append((d,wd,f,lab,items,foco))
    d+=dt.timedelta(1)
assert len(cal)==71 and next(it,None) is None
assert sum(1 for c in cal if c[2] in '1234')==50
dates=[c[0] for c in cal]; assert dates==[dt.date(2026,11,14)+dt.timedelta(i) for i in range(71)]
cnt={k:sum(1 for c in cal if c[2]==k) for k in '123456-'}
print(cnt)
def f(d): return d.strftime('%d/%m/%Y')
micro=[('20:00–20:50','Teoria ativa: Guia do tópico + livro/lei indicados (marcar prazos, quóruns, valores)'),('20:50–21:00','Pausa'),('21:00–22:10','Questões: 5 do Guia por tópico + banco extra; correção comentada'),('22:10–22:20','Pausa'),('22:20–23:00','Revisão ativa: resumo de 1 página/flashcards, caderno de erros, revisão espaçada D+1 e D+7')]
# MD
o=[]
o.append('# Cronograma de Estudos — Concurso SFCO\n\n**Prova:** 24/01/2027 (domingo) · **Período:** 14/11/2026 (sábado) a 23/01/2027 · **71 dias exatos** · base 3h/dia (20h–23h), domingos de folga.\n')
o.append('## 1. Peso da prova e distribuição de dias\n')
o.append('| Disciplina | Tópicos | Páginas | Questões na prova | Peso | Dias (fase principal) | Dias de retorno |\n|---|---|---|---|---|---|---|')
o.append('| Conhecimento Específico | 36 | 87 | 35 | 58,3% | 19 | 3 |\n| Legislação | 34 | 82 | 10 | 16,7% | 14 | 2 |\n| Língua Portuguesa | 33 | 45 | 10 | 16,7% | 11 | – |\n| Matemática | 16 | 32 | 5 | 8,3% | 6 | – |\n| **Total** | **119** | **246** | **60** | 100% | **50** | **5** |\n')
o.append('Critério: índice = tópicos + questões da prova (Esp 71, Leg 44, Port 43, Mat 21; total 179). Proporção sobre os 50 dias da fase principal: Esp 19,8 → 19; Leg 12,3; Port 12,0; Mat 5,9. Ajustes: Legislação ganhou 14 dias (82 págs de leis densas, com artigos/prazos/quóruns) e Português 11 (tópicos curtos, 45 págs). Específico tem a maior fatia e ainda recebe 3 dias de retorno + blitz dedicada.\n')
o.append('**Contagem dos 71 dias:** 50 dias de fase principal + 5 de retorno + 7 de blitz (17–23/01) + 9 domingos de folga (15, 22, 29/11; 06, 13, 20, 27/12; 03, 10/01) = 71.\n')
o.append('## 2. Micro-estrutura do bloco de 3h (20h–23h)\n\n| Horário | Atividade |\n|---|---|')
for a,b in micro:o.append(f'| {a} | {b} |')
o.append('\nNo último dia de cada disciplina, troque 30 min de teoria por mini-simulado de 40 questões.\n')
o.append('## 3. Ordem das fases\n\n1. Conhecimento Específico · 2. Legislação · 3. Língua Portuguesa · 4. Matemática · 5. Retorno rápido a Específico e Legislação · 6. **17–23/01 Revisão Blitz** (somente questões, prazos/quóruns, fórmulas, pegadinhas e simulados). Datas exatas na tabela abaixo.\n')
o.append('> **Domingo 17/01:** exceção ao descanso. É o primeiro dia da Blitz: Simulado 1 completo de 4h no horário da prova (manhã) e noite livre. Os demais domingos (15/11 a 10/01) são folga; o domingo 24/01 é a prova.\n')
o.append('## 4. Calendário diário (71 dias)\n\n| # | Data | Dia | Fase | Disciplina | Tópicos (títulos exatos dos Guias) / foco |\n|---|---|---|---|---|---|')
for i,(d_,wd,fa,lab,items,foco) in enumerate(cal,1):
    body='<br>'.join(items+[f'*{foco}*']) if items else foco
    o.append(f'| {i} | {f(d_)} | {wd} | {fa if fa!="-" else "–"} | {lab} | {body} |')
o.append(f'| 72 | 24/01/2027 | Domingo | – | **PROVA** | Café leve, chegar cedo, documento + caneta preta. |\n')
o.append('''## 5. Avaliação de suficiência das 3h/dia

**Capacidade:** 55 dias Mon–Sáb × 3h = 165h na fase principal+retorno, mais 6 × 3h de blitz (≈ 18h) → ~**183h** líquidas (~155h de estudo efetivo descontando pausas).

**Demanda estimada:** 246 págs dos Guias (~4 min/pág com anotações ≈ 16h) + 695 questões (~3 min com correção ≈ 35h) + leitura dos livros e textos de lei (Lei 14.133, Lei 4.320, LOM, Estatuto, Regimento, Plano de Cargos, Di Pietro, gramática) ≈ 80–100h + revisões e 2 simulados ≈ 25h → **≈ 160–180h**.

**Conclusão:** 3h/dia (seg–sáb) é **suficiente apenas no limite**, sem folga para atrasos, sobretudo em Específico (36 tópicos em 19 dias, 2 por dia) e Legislação (14 dias para 34 tópicos densos).

**Recomendação exata:** complementar com **+2 horas em cada um dos 9 domingos de folga** (15, 22, 29/11; 06, 13, 20, 27/12; 03, 10/01), por exemplo 9h–11h, dedicadas a questões e revisão da semana/reposição de atrasos = **+18h** (total ≈ 201h). Se o domingo for sagrado, alternativa: +30 min por dia (antes das 20h, ex.: 19h30) = +27h. Não é necessário passar de 3h45/dia.

## 6. Regras de ouro
- Revisão espaçada: D+1, D+7, D+21 (os dias de retorno e a blitz cobrem a última).
- Caderno de erros único por disciplina; na blitz reler só ele.
- Se atrasar, corte teoria dos tópicos "só Superior/gold" menos prováveis antes de cortar questões.
- Nunca conteúdo novo nos últimos 3 dias.
''')
open('Cronograma_Estudos_SFCO.md','w',encoding='utf8').write('\n'.join(o))
# TeX
def tx(s):
    return s.replace('\\','\\textbackslash{}').replace('&','\\&').replace('%','\\%').replace('§','\\S{}').replace('#','\\#').replace('_','\\_')
col={'1':'teal!15','2':'blue!10','3':'orange!15','4':'purple!12','5':'yellow!25','6':'red!12','-':'gray!10'}
t=[r'''\documentclass[10pt,a4paper]{article}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}\usepackage[brazil]{babel}
\usepackage{longtable,booktabs,array,lmodern}\usepackage[table]{xcolor}
\usepackage[margin=1.6cm]{geometry}\usepackage{hyperref}
\definecolor{navy}{HTML}{1F3A5F}
\newcommand{\secao}[1]{\section*{\color{navy}#1}}
\begin{document}
{\LARGE\bfseries\color{navy} Cronograma de Estudos --- Concurso SFCO}\\[2pt]
\textbf{Prova:} 24/01/2027 (domingo) \quad \textbf{Período:} 14/11/2026 a 23/01/2027 --- \textbf{71 dias} \quad Base: 3h/dia (20h--23h), domingos de folga.
\secao{1. Peso da prova e distribuição de dias}
\begin{tabular}{lrrrrrr}\toprule Disciplina & Tópicos & Págs & Questões & Peso & Dias principais & Retorno\\\midrule
Conhecimento Específico & 36 & 87 & 35 & 58,3\% & 19 & 3\\
Legislação & 34 & 82 & 10 & 16,7\% & 14 & 2\\
Língua Portuguesa & 33 & 45 & 10 & 16,7\% & 11 & --\\
Matemática & 16 & 32 & 5 & 8,3\% & 6 & --\\\midrule
\textbf{Total} & 119 & 246 & 60 & 100\% & 50 & 5\\\bottomrule\end{tabular}

\medskip Critério: índice = tópicos + questões (Esp 71, Leg 44, Port 43, Mat 21; total 179), aplicado sobre 50 dias: Esp 19,8; Leg 12,3; Port 12,0; Mat 5,9. Ajuste: Legislação 14 dias (leis densas) e Português 11. Contagem: 50 principais + 5 retorno + 7 blitz + 9 domingos de folga = 71.
\secao{2. Micro-estrutura do bloco de 3h}
\begin{tabular}{ll}\toprule Horário & Atividade\\\midrule
''']
for a,b in micro:t.append(f'{a} & {tx(b)}\\\\\n')
t.append(r'''\bottomrule\end{tabular}
\secao{3. Ordem das fases}
1) Conhecimento Específico; 2) Legislação; 3) Língua Portuguesa; 4) Matemática; 5) retorno rápido a Específico e Legislação; 6) \textbf{Blitz 17--23/01}: questões, prazos/quóruns, fórmulas, pegadinhas e simulados.

\textbf{Domingo 17/01:} exceção ao descanso; primeiro dia da Blitz, com Simulado 1 de 4h no horário da prova e noite livre. Demais domingos (15/11 a 10/01) são folga.
\secao{4. Calendário diário}
\small\setlength{\tabcolsep}{3pt}
\begin{longtable}{@{}r l l p{3.3cm} p{9.2cm}@{}}\toprule \# & Data & Dia & Fase / disciplina & Tópicos e foco\\\midrule\endfirsthead
\toprule \# & Data & Dia & Fase / disciplina & Tópicos e foco\\\midrule\endhead
\bottomrule\endfoot
''')
for i,(d_,wd,fa,lab,items,foco) in enumerate(cal,1):
    body='\\newline '.join([tx(x) for x in items]+['\\emph{'+tx(foco)+'}']) if items else tx(foco)
    t.append(f'\\rowcolor{{{col[fa]}}} {i} & {d_.strftime("%d/%m/%y")} & {wd[:3]} & {tx(lab)} & {body}\\\\\n')
t.append(r'\rowcolor{green!20} 72 & 24/01/27 & Dom & \textbf{PROVA} & Café leve, chegar cedo, documento e caneta preta.\\'+'\n\\end{longtable}\n')
t.append(r'''\normalsize\secao{5. Avaliação de suficiência das 3h/dia}
\textbf{Capacidade:} 55 dias seg--sáb $\times$ 3h = 165h + 6 dias de blitz $\times$ 3h (18h) $\approx$ \textbf{183h} (cerca de 155h efetivas, sem pausas).

\textbf{Demanda:} 246 págs (4 min/pág $\approx$ 16h) + 695 questões (3 min $\approx$ 35h) + livros e leis (Lei 14.133, 4.320, LOM, Estatuto, Regimento, Plano de Cargos, Di Pietro, gramática) $\approx$ 80--100h + revisões e 2 simulados $\approx$ 25h $\Rightarrow$ \textbf{160--180h}.

\textbf{Conclusão:} 3h/dia (seg--sáb) é suficiente \emph{no limite}, sem folga para atrasos, principalmente em Específico (2 tópicos/dia) e Legislação.

\textbf{Recomendação exata:} complementar com \textbf{+2h em cada um dos 9 domingos de folga} (15, 22, 29/11; 06, 13, 20, 27/12; 03, 10/01), p.\,ex. 9h--11h, para questões e reposição de atrasos: \textbf{+18h} (total $\approx$ 201h). Alternativa: +30 min/dia de seg a sáb (antes das 20h), $\approx$ +27h. Não é preciso passar de 3h45/dia.
\secao{6. Regras de ouro}
\begin{itemize}\item Revisão espaçada D+1, D+7, D+21. \item Caderno de erros por disciplina; na blitz releia só ele. \item Se atrasar, corte teoria dos tópicos menos prováveis antes de cortar questões. \item Sem conteúdo novo nos últimos 3 dias.\end{itemize}
\end{document}
''')
open('Cronograma_Estudos_SFCO.tex','w',encoding='utf8').write(''.join(t))
