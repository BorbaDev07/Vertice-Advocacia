"""Gera o site. Edite os dados abaixo e rode: python3 build.py"""
import os
SITE_URL=""  # domínio publicado, para gerar o sitemap
# slug: (nome, descrição, temas)
AREAS={"empresarial":("Direito Empresarial","Estruturação e rotina jurídica de empresas.",["Societário","Acordos entre sócios","Governança"]),
"civil":("Direito Civil","Obrigações, responsabilidade e direitos patrimoniais.",["Responsabilidade civil","Cobranças","Posse e propriedade"]),
"trabalhista":("Direito Trabalhista","Orientação sobre relações de trabalho.",["Consultoria preventiva","Políticas internas","Contencioso"]),
"tributario":("Direito Tributário","Análise de obrigações e riscos fiscais.",["Planejamento lícito","Processo administrativo","Execução fiscal"]),
"imobiliario":("Direito Imobiliário","Segurança em negócios com imóveis urbanos e rurais.",["Análise documental","Locações","Regularização"]),
"familia-sucessoes":("Direito de Família e Sucessões","Condução cuidadosa de questões familiares e patrimoniais.",["Inventário","Planejamento sucessório","Mediação"]),
"contratual":("Direito Contratual","Elaboração, revisão e negociação de contratos.",["Análise de cláusulas","Negociação","Distratos"]),
"agronegocio":("Direito do Agronegócio","Apoio jurídico às atividades rurais.",["Arrendamento e parceria","Crédito rural","Contratos agrários"])}
TEAM={"gabriel-monteiro":("Dr. Gabriel Monteiro","Sócio","Direito Empresarial","Pós-graduação em Direito Societário","OAB/MS 00.001"),
"helena-vasconcelos":("Dra. Helena Vasconcelos","Sócia","Direito Civil e Contratual","Mestrado em Direito Civil","OAB/MS 00.002"),
"ricardo-almeida":("Dr. Ricardo Almeida","Advogado","Direito Tributário","Especialização em Direito Tributário","OAB/MS 00.003")}
# slug: (título, categoria, data, resumo, parágrafos)
POSTS={"prevencao-juridica":("Planejamento empresarial: a importância da prevenção jurídica","Empresarial","10/11/2026","Rever rotinas antes do conflito ajuda a decidir com clareza.",["A prevenção começa pelo mapeamento das relações da empresa: sócios, equipe, clientes e fornecedores.","Documentos atualizados e responsabilidades definidas reduzem ambiguidades. Cada negócio exige análise própria."]),
"contratos-antes-de-assinar":("Contratos empresariais: cuidados antes de assinar","Contratos","24/11/2026","Objeto, prazos e saída merecem leitura atenta.",["Confirme quem assina e se essa pessoa tem poderes para representar a parte.","Descreva o objeto, os prazos, os critérios de entrega, as penalidades e as hipóteses de encerramento."]),
"planejamento-sucessorio":("Gestão patrimonial e planejamento sucessório","Família e Sucessões","07/12/2026","Organizar o patrimônio envolve pessoas, regras e tributos.",["O primeiro passo é reunir informações sobre bens, dívidas e composição familiar.","Testamento, doação e outras ferramentas têm requisitos e limites legais, e devem ser avaliadas caso a caso."])}
NAV=[("index","Início"),("sobre","O Escritório"),("atuacao","Áreas de Atuação"),("equipe","Nossa Equipe"),("artigos","Conteúdos"),("contato","Contato")]
urls=[]
def fig(name,alt,r,lazy=True):
    path=f"assets/images/{name}.webp"
    img=f'<img src="{r}{path}" alt="{alt}" width="1200" height="1500"{" loading=lazy" if lazy else ""}>' if os.path.exists(path) else ""
    return f'<figure>{img}</figure>'
def page(path,title,desc,h1,body,img="hero",lead=None,extra=""):
    r="../"*path.count("/"); urls.append(path)
    links="".join(f'<a href="{r}{s}.html"{" aria-current=page" if path==s+".html" else ""}>{n}</a>' for s,n in NAV)
    areas="".join(f'<a href="{r}atuacao/{s}.html">{a[0]}</a>' for s,a in AREAS.items())
    html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Vértice Advocacia</title><meta name="description" content="{desc}"><meta property="og:title" content="{title} | Vértice Advocacia"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Manrope:wght@400;600&display=swap" rel="stylesheet"><link rel="stylesheet" href="{r}css/style.css"><script>document.documentElement.className="js"</script></head><body>
<a class="skip" href="#main">Ir para o conteúdo</a><div id="progress"></div>
<header><a class="logo" href="{r}index.html">VÉRTICE</a><button id="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav">{links}</nav></header>
<main id="main"><div class="hero{'' if path=='index.html' else ' sub'}">{fig(img,"Ambiente corporativo",r,False)}<h1>{h1}</h1><p>{lead or desc}</p>{extra}</div>{body.replace("{r}",r)}</main>
<footer class="rv"><div class="grid"><div><p class="logo">VÉRTICE</p><p>Estratégia jurídica para decisões que importam.</p></div><div>{links}</div><div>{areas}</div></div>
<p>(67) 0000-0000, contato@vertice.example, Campo Grande/MS<br>Instagram e LinkedIn: perfis demonstrativos, ainda sem endereço.</p><a href="{r}privacidade.html">Política de Privacidade</a>
<small>© 2026 Vértice Advocacia. Site fictício de portfólio da B7 Digital: pessoas, inscrições e contatos são demonstrativos.</small></footer>
<button id="top" hidden>Topo</button><script src="{r}js/config.js"></script><script src="{r}js/main.js"></script></body></html>'''
    os.makedirs(os.path.dirname(path) or ".",exist_ok=True); open(path,"w").write(html)
sec=lambda c,cls="":f'<section class="{cls}"><div class="rv">{c}</div></section>'
rows="".join(f'<a class="row" href="{{r}}atuacao/{s}.html"><i></i><h3>{n}</h3><p>{d}</p><span>Conheça nossa atuação</span></a>' for s,(n,d,t) in AREAS.items())
team='<div class="grid">'+"".join(f'<a href="{{r}}equipe/{s}.html">{{F{s}}}<h3>{v[0]}</h3><p>{v[1]}, {v[2]}<br><small>{v[4]} (fictício)<br>{v[3]} (fictício)</small></p></a>' for s,v in TEAM.items())+'</div>'
posts='<div class="grid">'+"".join(f'<a href="{{r}}artigos/{s}.html">{{F{s}}}<small>{v[1]}, {v[2]}</small><h3>{v[0]}</h3><p>{v[3]}</p><u>Ler artigo</u></a>' for s,v in POSTS.items())+'</div>'
def figs(html,r):
    for s,v in list(TEAM.items())+list(POSTS.items()): html=html.replace("{F"+s+"}",fig(s,v[0],r))
    return html
about=f'<div class="split"><div><h2>Visão estratégica. Atuação responsável.</h2><p>A Vértice parte de uma ideia simples: antes de propor um caminho, é preciso entender o negócio, a família ou o patrimônio envolvido.</p><p>Explicamos riscos e alternativas em linguagem clara, sem prometer resultados.</p><a class="btn" href="sobre.html">Conheça o escritório</a></div>{fig("office","Sala de reunião","")}</div>'
pillars='<div class="split"><h2>Como trabalhamos</h2><ul class="pillars">'+"".join(f"<li>{x}</li>" for x in ["Atendimento personalizado","Análise estratégica","Prevenção de riscos","Visão multidisciplinar","Compromisso profissional"])+'</ul></div>'
cta=sec('<h2>Conheça nossos canais institucionais</h2><a class="btn" href="{r}contato.html">Fale com o escritório</a>',"dark")
fields="".join(f'<label>{l}<input name="{l}" type="{t}" autocomplete="{a}" required></label>' for l,t,a in [("Nome","text","name"),("E-mail","email","email"),("Telefone","tel","tel"),("Assunto","text","off")])
contact=f'<div class="split"><div><h2>Contato e localização</h2><p>Telefone: (67) 0000-0000<br>E-mail: contato@vertice.example<br>Endereço demonstrativo: Centro, Campo Grande/MS<br>Segunda a sexta, das 8h às 18h</p><a href="https://www.google.com/maps/search/?api=1&query=Centro+Campo+Grande+MS" target="_blank" rel="noopener">Ver a região no mapa</a></div><form novalidate>{fields}<label>Mensagem<textarea name="Mensagem" rows="4" required></textarea></label><button class="btn">Enviar pelo WhatsApp</button><p id="status" role="status"></p></form></div>'
page("index.html","Início","Atuação jurídica estratégica, orientada pela excelência técnica, prevenção de riscos e construção de soluções consistentes.","Estratégia jurídica para decisões que importam.",
 figs(sec(about)+sec("<h2>Áreas de atuação</h2>"+rows,"")+sec(pillars,"dark")+sec("<h2>Nossa equipe</h2>"+team)+sec("<h2>Conteúdos</h2>"+posts,"mist")+cta+sec(contact),""),
 extra='<div><a class="btn" href="sobre.html">Conheça o escritório</a><a class="btn" href="atuacao.html">Nossas áreas de atuação</a><p><small style="color:#fff">Role para conhecer</small></p></div>')
page("sobre.html","O Escritório","História, filosofia, missão e valores da Vértice.","O Escritório",sec(f'<div class="split"><div><h2>História</h2><p>Na narrativa fictícia deste projeto, a Vértice nasceu em Campo Grande para aproximar a técnica jurídica das decisões do dia a dia.</p><h2>Filosofia e posicionamento</h2><p>Entender o contexto, antecipar riscos e orientar com franqueza.</p><h2>Missão</h2><p>Oferecer orientação consistente para pessoas e empresas.</p><h2>Valores</h2><ul><li>Ética e sigilo</li><li>Clareza</li><li>Responsabilidade</li></ul></div>{fig("sobre","Escritório","")}</div>')+cta,"office")
page("atuacao.html","Áreas de Atuação","Conheça as oito especialidades da Vértice.","Áreas de atuação",sec(rows))
for s,(n,d,t) in AREAS.items():
    page(f"atuacao/{s}.html",n,d,n,sec(f'<h2>Principais temas</h2><ul>{"".join(f"<li>{x}</li>" for x in t)}</ul><h2>Como funciona a atuação</h2><p>Começamos pela escuta e pela análise dos documentos. Em seguida, apresentamos riscos e alternativas e acompanhamos o caminho escolhido.</p><p>A equipe integra esta área às demais sempre que o caso pede visão multidisciplinar.</p><a class="btn" href="{{r}}contato.html">Entrar em contato</a>'),s)
page("equipe.html","Nossa Equipe","Profissionais fictícios da Vértice.","Nossa equipe",figs(sec(team),""))
for s,v in TEAM.items():
    page(f"equipe/{s}.html",v[0],f"Perfil demonstrativo: {v[2]}.",v[0],sec(f'<div class="split"><div><h2>{v[1]}</h2><p>Atua em {v[2]}, com atenção ao contexto de cada cliente.</p><p>Formação fictícia: {v[3]}.<br>{v[4]} (número demonstrativo).</p><a class="btn" href="{{r}}contato.html">Entrar em contato</a></div>{fig(s,v[0],"../")}</div>'),s)
cats=sorted({v[1] for v in POSTS.values()})
page("artigos.html","Conteúdos","Artigos demonstrativos por categoria.","Conteúdos",figs(sec("<p>Categorias: "+", ".join(cats)+"</p>"+posts),""))
for s,v in POSTS.items():
    page(f"artigos/{s}.html",v[0],v[3],v[0],sec(f'<p><small>{v[1]}, {v[2]} (data fictícia)</small></p>'+"".join(f"<p>{p}</p>" for p in v[4])+'<p><small>Conteúdo demonstrativo e informativo; não substitui consulta jurídica.</small></p><a href="{r}artigos.html">Voltar aos conteúdos</a>'),s)
page("contato.html","Contato","Canais institucionais e formulário.","Contato",sec(contact))
page("privacidade.html","Política de Privacidade","Como o site demonstrativo trata dados.","Política de Privacidade",sec('<p>Este site não armazena os dados do formulário. Com um número configurado, o texto é levado ao WhatsApp, sujeito à política desse serviço. As fontes são carregadas do Google Fonts. Revise este texto antes de qualquer uso real.</p>'))
page("404.html","Página não encontrada","O endereço não existe neste site.","Página não encontrada",sec('<a class="btn" href="index.html">Voltar ao início</a>'))
open("robots.txt","w").write("User-agent: *\nAllow: /\n"+(f"Sitemap: {SITE_URL}/sitemap.xml\n" if SITE_URL else ""))
if SITE_URL: open("sitemap.xml","w").write('<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE_URL}/{u}</loc></url>" for u in urls if u!="404.html")+"</urlset>")
print(len(urls),"páginas")
