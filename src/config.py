"""
Configurações do projeto 5: quais habilidades as vagas pedem em 10 áreas? (Indeed Brasil)

Os padrões (regex) são aplicados em texto normalizado: minúsculo e SEM acentos.
"""

# ---------------------------------------------------------------------------
# Coleta: Indeed Brasil, 10 áreas, 4 a 5 termos de busca por área
# ---------------------------------------------------------------------------
COUNTRY_INDEED = "Brazil"
LOCAL = "Brazil"
VAGAS_POR_TERMO = 600        # o Indeed devolve até ~1.000 por busca; 600 x 5 termos já cobre a meta
DIAS_ATRAS = 90
PAUSA_ENTRE_BUSCAS = 20      # segundos

TERMOS_POR_AREA = {
    "Dados": ["analista de dados", "cientista de dados", "engenheiro de dados", "analista de BI", "data analyst"],
    "Tecnologia": ["desenvolvedor", "programador", "analista de sistemas", "analista de suporte técnico", "devops"],
    "Finanças": ["analista financeiro", "contador", "analista contábil", "assistente financeiro", "analista fiscal"],
    "RH": ["analista de RH", "recursos humanos", "recrutador", "departamento pessoal", "business partner RH"],
    "Vendas": ["vendedor", "executivo de vendas", "representante comercial", "consultor comercial", "SDR"],
    "Marketing": ["analista de marketing", "marketing digital", "social media", "analista de growth", "trafego pago"],
    "Operações e logística": ["analista de logística", "supply chain", "analista de operações", "comprador", "analista de PCP"],
    "Atendimento e CS": ["atendimento ao cliente", "customer success", "analista de sucesso do cliente", "SAC", "suporte ao cliente"],
    "Produto e design": ["product manager", "product owner", "UX designer", "designer gráfico", "product designer"],
    "Administrativo": ["assistente administrativo", "auxiliar administrativo", "analista administrativo", "recepcionista", "secretária"],
}
AREAS = list(TERMOS_POR_AREA)

# ---------------------------------------------------------------------------
# Área da vaga pelo TÍTULO (não pelo termo de busca). A ordem importa: a primeira
# regra que bater decide. Ex.: "Analista de Dados de RH" -> Dados; "Assistente
# Administrativo Financeiro" -> Finanças.
# ---------------------------------------------------------------------------
TITULO_FORA = r"entrada de dados|digitador|protecao de dados|\bdpo\b|\blgpd\b|motorista|ajudante|operador de (empilhadeira|maquina|producao)"
REGRAS_AREA = [
    ("Dados", r"(analista|cientista|engenheir\S*|especialista|coordenador\S*|gerente|estagiari\S*|assistente|lider|head|arquitet\S*)"
              r"(\s*\(a\))?\s+(de\s+)?(dados|bi\b|business intelligence|analytics|data)\b|data (analyst|scientist|engineer)|"
              r"business intelligence|power bi|analytics engineer|\bbi\b analyst|analista bi\b|estagi\S* (em|de) (dados|bi)\b|"
              r"(engenharia|ciencia|analise|qualidade|governanca|arquitetura) de dados|data analytics|pessoa (analista )?de dados|profissional de dados"),
    ("Produto e design", r"product (manager|owner|designer|design|ops|lead)|gerente de produto|\bpo\b|\bpm\b|\bux\b|\bui\b|designer|"
                         r"design (de produto|grafico)|web ?design"),
    ("Atendimento e CS", r"customer success|sucesso do cliente|\bcs\b|\bsac\b|suporte ao cliente|atendimento|atendente|"
                         r"customer (support|service|experience)|relacionamento com (o )?cliente|teleatendimento|telemarketing|call ?center|"
                         r"experiencia do cliente|\bcx\b"),
    ("Tecnologia", r"desenvolvedor|developer|programador|engenheir\S* de software|software engineer|analista de sistemas|"
                   r"analista de (suporte|infraestrutura|redes|ti|seguranca)|suporte (tecnico|de ti|n[123])|tecnico (de|em) (informatica|ti)|"
                   r"\bti\b|devops|\bsre\b|\bqa\b|analista de testes|full ?stack|front ?end|back ?end|cloud|banco de dados|\bdba\b|"
                   r"cientista da computacao|helpdesk|help desk|service desk|infraestrutura|analista de tecnologia|"
                   r"(desenvolvimento|engenharia) de software|ciber|cyber|\baws\b|suporte - sistemas"),
    ("Finanças", r"financeir|contab|contador|fiscal|tribut|controladoria|controller|tesourari|faturamento|cobranca|"
                 r"contas a (pagar|receber)|credito|auditor|fp&a|custos|\bdp financeiro"),
    ("RH", r"\brh\b|recursos humanos|departamento pessoal|\bdp\b|recrut|talent|\bpeople\b|gente e gestao|folha de pagamento|"
           r"treinamento e desenvolvimento|\bt&d\b|hrbp|business partner (de |of )?(rh|hr|people|gente)|\bhr\b|tech recruiter|"
           r"remuneracao|people analytics|people ops"),
    ("Marketing", r"marketing|social media|midias? socia|\bseo\b|trafego|growth|conteudo|copywriter|branding|comunicacao|"
                  r"influenc|redator|\bmidia\b|\bcrm\b|trade marketing|e-?mail marketing|inteligencia de mercado|e-?commerce"),
    ("Vendas", r"vend|comercial|\bsdr\b|\bbdr\b|account (executive|manager)|executivo de contas|representante|key account|"
               r"inside sales|consultor de negocios|executiv\S* de negocios|closer|\bsales\b"),
    ("Operações e logística", r"logistic|supply|operacoes|operacional|estoque|almoxarif|compras|comprador|suprimentos|"
                              r"expedicao|transporte|frota|armazem|\bpcp\b|planejamento de (producao|demanda|materiais)|"
                              r"importacao|exportacao|comercio exterior|comex|distribuicao|materia(l|is)\b|procurement|inventario|fulfillment|s&op"),
    ("Administrativo", r"administrativ|recepcionista|secretari|escritorio|office|assistente de diretoria"),
]


# Senioridade (título)
SENIORIDADE = [
    ("Estágio", r"estagi|\bintern\b|internship"),
    ("Júnior", r"junior|\bjr\b|\bi\b$|\bi\s*[-|(,]|trainee|entry[- ]level|\bassociate\b"),
    ("Pleno", r"pleno|\bpl\b|\bii\b|mid[- ]level"),
    ("Sênior", r"senior|\bsr\b|\biii\b|\biv\b|especialista|specialist|\blead\b|lider|\bstaff\b|principal"),
]
SEM_SENIORIDADE = "Não informado"
MIN_VAGAS_GRUPO = 50        # júnior × sênior só é mostrado se os dois grupos tiverem isso

# Modelo de trabalho (igual ao projeto 2, com termos em inglês)
MODELO_TRABALHO = [
    ("Híbrido", r"hibrid|hybrid"),
    ("Remoto", r"remot|home ?office|anywhere|100% online|trabalho a distancia|work from home"),
    ("Presencial", r"presencial|on-?site|in loco|in[- ]office"),
]

# ---------------------------------------------------------------------------
# IA: o que conta como "a vaga pede conhecimento em IA"

# Tipos de IA. Uma vaga pode ter mais de um tipo. O último ("IA" sem especificar) só fica
# quando a vaga não cita nenhum dos tipos específicos.
TIPOS_IA = {
    "IA generativa / LLMs": r"ia generativa|ias generativas|generative ai|\bgen ?ai\b|\bllms?\b|large language models?|modelos? de linguagem|\bslms?\b|foundation models?",
    "Ferramentas (ChatGPT, Copilot, Gemini, Claude)": r"chat ?gpt|\bopenai\b|\bgpt[- ]?\d|\bgpts?\b|\bcopilot\b|\bgemini\b|\bclaude\b|\bperplexity\b|\bnotebooklm\b",
    "Prompt engineering": r"prompt (engineering|design)|engenharia de prompts?|\bprompting\b|\bprompts\b|criacao de prompts?",
    "Agentes de IA": r"agentes? (de |com )?(ia|ai|inteligencia artificial)\b|\bai agents?\b|\bagentic\b|agentes inteligentes|agentes autonomos|multi-?agent",
    "RAG / LangChain / vetores": r"\brag\b|retrieval[- ]augmented|\blangchain\b|\blanggraph\b|\bllamaindex\b|vector (database|db|store|search)|bancos? (de dados )?vetoria",
    "Só \"IA\", sem especificar": r"inteligencia artificial|artificial intelligence|\bias?\b|\bai\b|\bai/ml\b|\bia/ml\b",
}
# Machine Learning fica FORA da conta de "IA" (é contado à parte, para referência)
ML = r"machine learning|aprendizado de maquina|\bml\b|modelos? preditivos?|predictive model"

# Seções da descrição, reconhecidas pelo título da seção (ordem = prioridade)
SECAO = [
    ("Diferencial", r"diferencia|desejave|nice to have|preferred|bonus|\bplus\b|seria legal|ganha pontos|would be great|ideally"),
    ("Requisito", r"requisit|qualifica|o que (buscamos|esperamos|procuramos)|perfil|conhecimento|competencia|experiencia|"
                  r"o que voce (precisa|deve|traz)|para (se candidatar|essa vaga)|hard skills|habilidade|stack|tecnologias|ferramentas|"
                  r"obrigator|indispensav|necessari|formacao|requirements|qualifications|must have|what you (bring|need|have)|"
                  r"who you are|about you|sobre voce|skills|what we.?re looking for|you have|you bring|you.?ll need|"
                  r"what you.?(ll)? (bring|need|have)|bring to|you.?ll bring"),
    ("Atividade", r"responsabilidad|atribuic|atividade|o que voce (vai|ira) fazer|dia a dia|desafio|missao do cargo|objetivo do cargo|"
                  r"sua (missao|atuacao|rotina)|como voce vai|o que (fara|vai fazer)|voce (vai|ira)|"
                  r"responsibilities|what you.?ll do|the role|your role|duties|day to day|in this role|you will"),
    ("Geral", r"sobre (a|o) (vaga|oportunidade|posicao|funcao|cargo|time|area|projeto)|descricao (da vaga|do cargo|da posicao)|"
              r"job (description|summary|overview)|the opportunity|overview|position summary|summary"),
    ("Empresa/benefícios", r"sobre (a |o |nos|n[oó]s|a empresa|a companhia)|quem somos|beneficio|oferecemos|informacoes adicionais|"
                           r"valores|cultura|diversidade|missao|about (us|the company|the team|[a-z]+)|benefits|perks|compensation|"
                           r"salary|pay range|equal opportunity|eeo|etapas|processo seletivo|remuneracao|local|jornada|horario|"
                           r"modelo de (trabalho|contratacao)|regime|what we offer|why join"),
]

# Fora de seções de requisito/diferencial/atividade, a frase só conta se tiver uma
# palavra de exigência e NÃO tiver cara de apresentação da empresa.
PALAVRAS_EXIGENCIA = (r"conhecimento|experiencia|familiaridade|dominio|vivencia|habilidade|saber (usar|utilizar)|uso d[aeo]|"
                      r"utilizar|utilizacao|aplicar|aplicacao|automatiz|nocoes|interesse (em|por)|usuario de|"
                      r"requisit|diferencia|desejavel|desejaveis|capacidade de|"
                      r"experience|knowledge|familiar|proficien|understanding of|ability to|comfortable|skilled|"
                      r"expertise|required|must|preferred|nice to have|bonus|plus\b|leverag|using|\buse\b|\bapply|exposure")
PALAVRAS_DIFERENCIAL = (r"diferencia|desejavel|desejaveis|nice to have|preferred|bonus|\bplus\b|"
                        r"sera um|e um (diferencial|plus)|ideally|is a plus|a plus|desired|not required|optional")
PALAVRAS_EMPRESA = (r"\bsomos\b|nossa empresa|a empresa|nossos clientes|fundad|lider em|referencia em|nossa missao|"
                    r"transformacao digital|ajudamos|oferecemos|nosso time|nossa plataforma|nossas solucoes|"
                    r"\bwe are\b|\bwe.?re\b|our (company|mission|platform|clients|customers|products?)|founded|"
                    r"\bwe (build|help|use|believe)\b|is a leading|leader in")

# Em texto sem seção, frases que começam com verbo no infinitivo ("Automatizar rotinas com IA",
# "Aplicar IA generativa...") costumam ser tarefas ou requisitos da vaga: também contam.
VERBO_INICIO = r"^[+\-•·]?\s*[a-z]{3,}(ar|er|ir|or)\b"
# Sem seção, a apresentação da empresa costuma usar "nós": essas frases não contam
PALAVRAS_EMPRESA_GERAL = (PALAVRAS_EMPRESA + r"|\bnoss[oa]s?\b|\b(unimos|usamos|criamos|desenvolvemos|entregamos|"
                          r"atuamos|acreditamos|buscamos)\b|anos de (estrada|mercado|historia)|\bour\b|\bwe\b")

# Frases com IA que NUNCA contam, em qualquer seção:
#  - processo seletivo: "o uso de IA na entrevista é proibido", "usamos IA para triar currículos"
#  - curso/formação: "graduação em Ciência da Computação, IA ou áreas afins"
NAO_CONTA = (r"interview|entrevista|hiring (process|decision)|processo seletivo|recrut|recruit|candidate.? (use|usage)|"
             r"ai usage policy|resumes?|curriculo|application process|candidatura|identity verification|"
             r"(degree|graduacao|graduado|bacharel|formacao|formado|mestrado|master|ph\.?d|pos.?graduacao|"
             r"bachelor|curso)[^.;]{0,90}(inteligencia artificial|artificial intelligence|\bai\b|\bia\b)")
# Frases em que a IA é só o DESTINO dos dados ("pipelines que suportam iniciativas de IA",
# "preparar bases para modelos de IA") não pedem conhecimento em IA, a menos que a frase também
# tenha uma palavra de conhecimento/uso.
DADOS_PARA_IA = (r"(support|supporting|enable|enabling|power|powering|fuel|feed|ready for|\bfor\b|"
                 r"suportar|suportam|suporte a|apoiar|apoiando|alimentar|habilitar|viabilizar|\bpara\b)"
                 r"[^.;]{0,80}(\bai\b|\bia\b|inteligencia artificial|artificial intelligence|\bllms?\b|genai)")
PALAVRAS_CONHECIMENTO = (r"conhecimento|experiencia|familiaridade|dominio|vivencia|utilizar|\buso d|usar\b|aplicar|"
                         r"experience|knowledge|familiar|understanding|proficien|\buse\b|using|leverag|\bapply|expertise|"
                         r"desenvolver (solucoes|agentes|modelos|aplicacoes)|build(ing)? (ai|genai|llm|agent)")




# ---------------------------------------------------------------------------
# Habilidades. Cada uma: (grupo, regex). "Transversal" = faz sentido em qualquer área.
# ---------------------------------------------------------------------------
SKILLS = {
    # Transversais
    "Excel": ("Transversal", r"\bexcel\b|planilhas?\b"),
    "Excel avançado": ("Transversal", r"excel (avancado|intermediario)|procv|vlookup|tabelas? dinamicas?|pivot tables?|macros?\b|\bvba\b"),
    "Pacote Office": ("Transversal", r"pacote office|microsoft office|\bms office|office 365|microsoft 365|\bword\b"),
    "Inglês": ("Transversal", r"ingles|\benglish\b"),
    "Espanhol": ("Transversal", r"espanhol|spanish"),
    "Power BI": ("Transversal", r"power ?bi"),
    "SQL": ("Transversal", r"\bsql\b|mysql|postgres|sql server|\bpl/?sql"),
    "Python": ("Transversal", r"\bpython\b"),
    "CNH": ("Transversal", r"\bcnh\b|carteira de (habilitacao|motorista)|habilitacao (categoria|tipo|\b[abcde]\b)"),
    "Disponibilidade para viajar": ("Transversal", r"disponibilidade (para|de) viage|disponibilidade para viajar|viagens? frequentes"),
    "Google Workspace": ("Transversal", r"google (workspace|sheets|planilhas|docs|drive)|g ?suite"),
    "ERP (qualquer sistema)": ("Transversal", r"\berp\b"),
    "Comunicação": ("Transversal", r"comunicacao (clara|eficaz|assertiva|interpessoal|verbal|escrita|oral)|boa comunicacao|habilidades? de comunicacao"),
    # ERP / sistemas de gestão
    "SAP": ("ERP", r"\bsap\b|s/?4 ?hana"),
    "Totvs / Protheus": ("ERP", r"totvs|protheus|\brm\b totvs|datasul|winthor"),
    "Oracle (ERP)": ("ERP", r"oracle (ebs|erp|cloud|fusion|financials)|jd ?edwards"),
    "Senior": ("ERP", r"\bsenior sistemas\b|sistema senior|\bsenior (hcm|erp|x)\b"),
    "Sankhya": ("ERP", r"sankhya"),
    "Omie / Bling / Conta Azul": ("ERP", r"\bomie\b|\bbling\b|conta azul"),
    "Domínio (contábil)": ("ERP", r"dominio (sistemas|contabil|thomson)|sistema dominio|questor|alterdata"),
    # CRM e atendimento
    "Salesforce": ("CRM", r"salesforce"),
    "HubSpot": ("CRM", r"hubspot"),
    "RD Station": ("CRM", r"rd station|\brdstation"),
    "Pipedrive": ("CRM", r"pipedrive"),
    "CRM (qualquer sistema)": ("CRM", r"\bcrm\b"),
    "Zendesk": ("CRM", r"zendesk"),
    "Freshdesk / Movidesk / Intercom": ("CRM", r"freshdesk|movidesk|intercom|octadesk|\bblip\b"),
    # Marketing
    "Google Ads": ("Marketing", r"google ads|adwords"),
    "Meta Ads": ("Marketing", r"meta ads|facebook ads|instagram ads|gerenciador de anuncios"),
    "Google Analytics": ("Marketing", r"google analytics|\bga4\b"),
    "SEO": ("Marketing", r"\bseo\b"),
    "Canva": ("Marketing", r"\bcanva\b"),
    "Adobe (Photoshop / Illustrator)": ("Marketing", r"photoshop|illustrator|adobe (creative|cc|premiere|after effects|indesign)|premiere|after effects|indesign"),
    "Figma": ("Produto", r"\bfigma\b"),
    # RH
    "Gupy": ("RH", r"\bgupy\b"),
    "Workday": ("RH", r"workday"),
    "SuccessFactors": ("RH", r"successfactors|success factors"),
    "eSocial": ("RH", r"esocial"),
    "Folha de pagamento": ("RH", r"folha de pagamento|\bfolha\b"),
    "Legislação trabalhista": ("RH", r"legislacao trabalhista|rotinas trabalhistas|(conhecimento|dominio)s? (em|da|de|na) clt|direito do trabalho"),
    "LinkedIn Recruiter": ("RH", r"linkedin recruiter"),
    # Finanças
    "IFRS / CPC": ("Finanças", r"\bifrs\b|\bcpc\b|normas contabeis"),
    "SPED / obrigações fiscais": ("Finanças", r"\bsped\b|obrigacoes (fiscais|acessorias)|\bdctf|\becf\b|\becd\b|efd"),
    "Conciliações (bancária e contábil)": ("Finanças", r"concilia"),
    "CRC ativo": ("Finanças", r"\bcrc\b"),
    # Tecnologia
    "Java": ("Tecnologia", r"\bjava\b(?!\s*script)"),
    "JavaScript / TypeScript": ("Tecnologia", r"javascript|typescript|\bjs\b"),
    "React": ("Tecnologia", r"\breact\b|react\.?js|next\.?js"),
    "Node.js": ("Tecnologia", r"node\.?js|\bnode\b"),
    ".NET / C#": ("Tecnologia", r"\.net\b|dotnet|\bc#|c sharp|asp\.net"),
    "PHP": ("Tecnologia", r"\bphp\b|laravel"),
    "Go": ("Tecnologia", r"\bgolang\b|linguagem go\b|(desenvolvimento|experiencia|programacao|fundamentos) (em|com|de) go\b|(?<=, )go\b(?=[,/ ])|\bgo(?=, ?(python|java|node|rust|c#|kotlin))"),
    "AWS": ("Tecnologia", r"\baws\b|amazon web services"),
    "Azure": ("Tecnologia", r"\bazure\b"),
    "GCP": ("Tecnologia", r"\bgcp\b|google cloud"),
    "Docker": ("Tecnologia", r"docker"),
    "Kubernetes": ("Tecnologia", r"kubernetes|\bk8s\b"),
    "Git": ("Tecnologia", r"\bgit\b|github|gitlab"),
    "Linux": ("Tecnologia", r"linux"),
    "Cursor / Copilot": ("Tecnologia", r"\bcursor\b(?! (do|de|da) mouse)|copilot"),
    # Dados
    "Tableau": ("Dados", r"tableau"),
    "Looker": ("Dados", r"looker"),
    "Databricks": ("Dados", r"databricks"),
    "Snowflake": ("Dados", r"(?<!star/)(?<!star )\bsnowflake\b(?!\s*schema)"),
    "dbt": ("Dados", r"\bdbt\b"),
    "Spark": ("Dados", r"\bspark\b|pyspark"),
    # Operações
    "WMS / TMS": ("Operações", r"\bwms\b|\btms\b"),
    "Lean / Six Sigma": ("Operações", r"\blean\b|six sigma|seis sigma|kaizen|5s\b"),
    # Produto e gestão
    "Jira": ("Produto", r"\bjira\b"),
    "Scrum / Ágil": ("Produto", r"scrum|kanban|metodologias? ageis?|metodos? ageis?|\bagile\b"),
    "Notion / Miro": ("Produto", r"\bnotion\b|\bmiro\b"),
}

# Automação / no-code (o post do Reddit citou n8n, Workato, Retool)
SKILLS.update({
    "Automação (n8n, Zapier, Make, Power Automate)": ("Transversal", r"\bn8n\b|zapier|\bmake\.com|integromat|power automate|\brpa\b|uipath"),
})

# Habilidades mostradas no mapa de calor "o que todas as áreas pedem"
TRANSVERSAIS_MAPA = ["Excel", "Pacote Office", "Inglês", "Power BI", "SQL", "Python", "IA",
                     "CNH", "SAP", "Totvs / Protheus", "Salesforce", "CRM (qualquer sistema)"]
MIN_VAGAS_AREA = 300          # área com menos que isso é marcada como amostra pequena
TOP_POR_AREA = 10

AUTOR = "Gabriel Leonardelli"
