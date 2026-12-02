# Ajustes Hermes — registro de alterações

> **Para que serve:** registrar tudo que o **Hermes** alterou no site, para o Bimbord saber o que já foi feito e **evitar conflito** com edições feitas no Kilo Code (não acabarmos com duas versões diferentes do mesmo arquivo).
>
> **Como usar:** antes de pedir uma alteração no Kilo Code, confira aqui se aquele arquivo já foi mexido. Se for mexer no mesmo arquivo, atualize este registro também.

---

## ⚠️ Convenções importantes (ler antes de gerar código)

1. **Cards/grades NÃO podem ser renderizados por JavaScript.**
   O Tailwind Play CDN **não gera CSS** para conteúdo injetado via JS — os cards ficam em **coluna única**.
   → Cards e galerias devem ser **HTML estático**.
   → Quando o JS precisar montar uma grade (ex.: dados reais do Supabase no Acervo), use a classe **`.archive-grid`** (CSS puro em `css/style.css`), **não** utilitários Tailwind como `md:grid-cols-2`.

2. **Conteúdo ilustrativo sempre marcado** com badge "Imagem ilustrativa" / "Ilustrativo".
   (O site é vitrine para captar parceiros; o fictício é aceito, mas sempre sinalizado.)

3. **Credenciais nunca vão para o repositório.**
   R2 → `C:\Users\PRE-IMPRESSOR\R2\.r2-sagi.env` (já no `.gitignore`).
   A anon key do Supabase é pública por design (fica no `main.js`); a **service_role nunca** deve aparecer.

4. **Depois de qualquer alteração:**
   ```bash
   git add -A && git commit -m "descrição" && git push
   python scripts/_sync_drive.py    # sincroniza o backup do Google Drive
   ```

---

## 📄 Estrutura atual do site (28 páginas)

### 🌳 Hierarquia de navegação
```
Home (index.html)
├── Saúde        → consultorio-odontologico.html
├── Esporte      → esporte.html  (HUB)
│      ├── Jiu-Jitsu   → escola-jiu-jitsu.html
│      ├── Vôlei       → volei.html      ─┐ link cruzado
│      ├── Futevôlei   → futevolei.html  ─┘ para a Arena
│      ├── Musculação  → estudio-musculacao.html
│      ├── Natação     → natacao.html
│      └── Dança       → danca.html
├── Educação     → educacao.html
├── Cultura      → cultura.html
└── Preservação  → preservacao-ambiental.html

Quem Somos (quem-somos.html)
└── Seção "Nossas instalações" → instalacoes.html (HUB)
       ├── Arena de Futevôlei e Vôlei → arena-futevolei-volei.html
       ├── Consultório Odontológico   → consultorio-odontologico.html
       ├── Estúdio de Musculação      → estudio-musculacao.html
       └── Tatame (Jiu-Jitsu)         → escola-jiu-jitsu.html
```

### 📋 Lista de arquivos

| Arquivo | Página |
|---|---|
| `index.html` | Início (home) |
| `quem-somos.html` | Quem Somos (inclui a seção "Nossas instalações") |
| `instalacoes.html` | **HUB Instalações** (4 espaços) |
| `acoes.html` | Nossas Ações (6 cards → páginas individuais) |
| `esporte.html` | **HUB Esporte** (6 modalidades) |
| `consultorio-odontologico.html` | Ação: Consultório Odontológico |
| `estudio-musculacao.html` | Esporte: Musculação |
| `escola-jiu-jitsu.html` | Esporte: Jiu-Jitsu |
| `volei.html` | Esporte: Vôlei |
| `futevolei.html` | Esporte: Futevôlei |
| `natacao.html` | Esporte: Natação |
| `danca.html` | Esporte: Dança |
| `arena-futevolei-volei.html` | Ação: Arena de Futevôlei e Vôlei |
| `educacao.html` | Educação |
| `cultura.html` | Cultura |
| `acoes-solidarias.html` | Ação: Ações Solidárias |
| `preservacao-ambiental.html` | Preservação |
| `acervo.html` | Acervo (6 cards de categoria) |
| `acervo-esporte.html` | Acervo: Esporte |
| `acervo-saude.html` | Acervo: Saúde |
| `acervo-educacao.html` | Acervo: Educação |
| `acervo-cultura.html` | Acervo: Cultura |
| `acervo-preservacao.html` | Acervo: Preservação |
| `acervo-eventos.html` | Acervo: Eventos |
| `como-ajudar.html` | Como Ajudar |
| `lei-incentivo.html` | Lei de Incentivo |
| `transparencia.html` | Transparência |
| `contato.html` | Contato |

**Infraestrutura:** HTML + Tailwind CDN + JS vanilla (`js/main.js`, `js/hero.js`) + `css/style.css`.
**Dados dinâmicos:** Supabase (tabelas `arquivo`, `depoimentos`, `parceiros`, `galeria`, `contatos`, `leads_apoio`, `newsletter`).
**Mídias:** Cloudflare R2 (`midias-ser-sagi`).

---

## 📋 Histórico de ajustes

### 12/09/2026 (sessão 6) — Rodapé unificado e profissional (todas as páginas)

**Pedido:** criar o rodapé das páginas (baseado em referências de outros sites), usando **nossos dados** e **nossa estrutura de páginas**.

**Resultado:** rodapé novo aplicado nas **28 páginas**, com 4 colunas + barra de copyright:

| Coluna | Conteúdo |
|---|---|
| **Marca** | Nome + tagline "Sabedoria · Esforço · Resultado" + descrição + ícones de **Instagram** e **WhatsApp** + formulário de **newsletter** |
| **Navegação** | Início, Quem Somos, Nossas Ações, Esporte, Acervo, Como Ajudar |
| **Institucional** | Lei de Incentivo, Transparência, Instalações, Contato |
| **Contato** | 📍 Praia do Sagi, Baía Formosa/RN · 📸 @s.e.r_sagi · ✉️ sersagi2025@gmail.com · 📞 (84) 98655-3747 |

**Dados usados (oficiais):**
- Endereço: Praia do Sagi, Baía Formosa/RN
- Instagram: `@s.e.r_sagi` · WhatsApp: (84) 98655-3747 (link `wa.me/5584986553747`)
- E-mail: `sersagi2025@gmail.com`

**Detalhes técnicos:**
- O rodapé usa **texto** (não o logo em imagem) — o logo é escuro e não ficaria legível no fundo escuro do rodapé.
- O formulário de newsletter reusa o `data-form-type="newsletter"` → grava na tabela `newsletter` do Supabase (funciona em qualquer página).
- O link "Início" usa `href="./"` (consistente com a sessão 3).

**Arquivos:** `_rodape.py` (gerador) aplicado em todos os `*.html` (28 arquivos).

**Verificação:** 28/28 páginas com copyright e newsletter · tags balanceadas · páginas HTTP 200.

> 🟢 **Ajuste posterior (mesmo dia):** o fundo do rodapé era `bg-slate-950` (quase preto). A pedido, trocado para **`bg-leaf`** (o verde `#2e7d4f` do degradê do hero) — texto branco e detalhes mantidos.

---

### 11/09/2026 (sessão 5) — Correção: Valores e Objetivo apareciam como um card só

**Problema:** na página **Quem Somos**, os cards **"Valores"** e **"Objetivo"** apareciam grudados.
**Causa (bug de HTML):** o `<article>` de "Valores" **nunca foi fechado** — o de "Objetivo" ficou **aninhado dentro** dele. Resultado: a grade (`xl:grid-cols-4`) tinha apenas **3 filhos** em vez de 4.

**Solução:** bloco reescrito com **4 `<article>` irmãos**:
`Missão` · `Visão` · `Valores` · `Objetivo`

**Arquivo:** `quem-somos.html`

**Verificação:** balanceamento de tags OK (`article` 7/7 · `div` 31/31 · `section` 5/5 · `a` 25/25) · 4 cards confirmados · nenhum aninhamento · página HTTP 200.

> 💡 **Lição para o Kilo Code / futuras edições:** ao usar grades (`grid`), cada card precisa dos seus **próprios `<article>`…`</article>`** fechados. Um fechamento faltando faz dois cards virarem um (e o grid perde uma coluna).

---

### 11/09/2026 (sessão 4) — Instalações (hub + seção no Quem Somos + links cruzados)

**Decisão de arquitetura:** a "Arena de Futevôlei e Vôlei" não deveria virar sub-card de uma modalidade só (duplicaria texto). Optou-se por **Opção A + link cruzado**:
- Hub próprio de **Instalações** (mostra a estrutura para parceiros/Lei de Incentivo)
- **Link cruzado** das modalidades para onde acontecem (sem duplicar conteúdo)

**Criado:** `instalacoes.html` — hub com 4 cards (apontam para páginas que **já existiam**):
`arena-futevolei-volei.html` · `consultorio-odontologico.html` · `estudio-musculacao.html` · `escola-jiu-jitsu.html`

**Seção nova no `quem-somos.html`:** "Nossas instalações" (entre "Todos somos Sagi" e "Fundadores") — 4 cards compactos (só ícone + texto, sem imagem para não duplicar o visual) + botão para `instalacoes.html`.

**Link cruzado adicionado em:** `volei.html` e `futevolei.html` → caixa **"Onde acontece: Arena de Futevôlei e Vôlei"** com link para a página da arena.

**`js/main.js`:** nova lista `quemSomosSub = ['instalacoes.html']` — o menu destaca **"Quem Somos"** quando se está na página de Instalações (e a lógica virou `else if` para não haver conflito entre listas).

**Verificação:** 28/28 páginas HTTP 200 · 4 cards do hub OK · seção presente · links cruzados OK · **zero links quebrados**.

> 📌 **Onde fica o acesso:** a Instalações **não** está no menu principal (para não inchar). O caminho é **Quem Somos → seção "Nossas instalações"** e o link cruzado nas modalidades.

---

### 11/09/2026 (sessão 3) — URL do Início sem "index.html"

**Problema:** ao clicar em "Início" no menu, a barra de endereços mostrava `.../index.html`.

**Solução:** todos os links do menu/logo que apontavam para `index.html` passaram a apontar para a **raiz da pasta** (`./`). O servidor entrega o `index.html` automaticamente, e a URL fica limpa:
- Antes: `http://127.0.0.1:5501/index.html` ❌
- Agora: `http://127.0.0.1:5501/` ✅ *(e no site publicado: `bimbord.github.io/projeto_ser_sagi/`)*

**Escopo:** **83 links ajustados em 27 páginas** (logo + menu desktop + menu mobile + botões "voltar para o Início").

**Arquivos alterados:**
- Todos os `*.html` (27 arquivos) — `href="index.html"` → `href="./"`
- `js/main.js` — `setupActiveLinks()` agora entende o `./` como "index.html" (senão o menu não destacaria "Início" na home)

> ⚠️ **Atenção para quem editar:** se criar páginas novas, o link do Início deve ser `href="./"` (não `index.html`), e o link precisa continuar tendo o atributo `data-page-link` para o destaque do menu funcionar.

---

### 11/09/2026 (sessão 2) — Hierarquia de navegação: pilar → página → sub-página

**Pedido:** os cards da home precisam levar para páginas próprias, com sub-cards quando houver submodalidades.

**Criadas 7 páginas novas:**

| Página nova | O que é |
|---|---|
| `esporte.html` | **Hub Esporte** — banner + 6 cards de modalidade |
| `volei.html` | Modalidade: Vôlei |
| `futevolei.html` | Modalidade: Futevôlei |
| `natacao.html` | Modalidade: Natação |
| `danca.html` | Modalidade: Dança |
| `educacao.html` | Página de Educação (idiomas, informática, sustentabilidade) |
| `cultura.html` | Página de Cultura (origens indígenas, convivência, ações solidárias) |

**Cards da home (pilares) — destinos atualizados:**

| Card | Antes | Agora |
|---|---|---|
| Saúde | `consultorio-odontologico.html` | *(sem mudança)* |
| Esporte | `acoes.html` | **`esporte.html`** |
| Educação | `acoes.html` | **`educacao.html`** |
| Cultura | `acoes-solidarias.html` | **`cultura.html`** |
| Preservação | `preservacao-ambiental.html` | *(sem mudança)* |

**Hub Esporte — 6 cards de modalidade** (todos com página própria):
`escola-jiu-jitsu.html` · `volei.html` · `futevolei.html` · `estudio-musculacao.html` · `natacao.html` · `danca.html`

**Arquivos alterados:** `index.html` (destinos), `js/main.js` (lista `acoesSub` ampliada para o menu destacar "Nossas Ações" nas novas páginas).

**Verificação:** 27/27 páginas HTTP 200 · 5 pilares OK · 6 modalidades OK · **zero links quebrados**.

> 💡 **Observação:** a página antiga `arena-futevolei-volei.html` continua existindo (fala da arena como espaço).
> Ela **não** está no hub Esporte — se quiser aproveitá-la ou retirá-la, é só falar.

---

### 11/09/2026 — Sessão: correções, recuperação e navegação

#### 1. Grade do Acervo com dados reais (correção de bug)
- **Problema:** quando a tabela `arquivo` tinha fotos reais, os cards apareciam em **coluna única**.
- **Causa:** o Tailwind Play CDN não gera CSS para conteúdo injetado via JS.
- **Solução:** classe `.archive-grid` (CSS puro, responsiva 3/2/1 colunas).
- **Arquivos:** `css/style.css` (nova classe), `js/main.js` (`renderArchive` usa `.archive-grid`).

#### 2. Página do Consultório Odontológico — seção de galeria
- Adicionada a seção **"O consultório em imagens"** com **6 imagens ilustrativas** (todas com badge) + botão para o acervo de Saúde.
- **Arquivo:** `consultorio-odontologico.html`
- ⏳ **Pendente:** trocar as ilustrativas por fotos reais.

#### 3. Home — cards dos pilares agora são links
Os 5 cards da seção **"Nossos pilares"** deixaram de ser estáticos e passaram a levar para as ações:

| Card (home) | Vai para |
|---|---|
| Saúde | `consultorio-odontologico.html` |
| Esporte | `acoes.html` *(tem 3 ações: musculação, jiu-jitsu, arena)* |
| Educação | `acoes.html` *(ainda não existe página específica de educação)* |
| Cultura | `acoes-solidarias.html` |
| Preservação | `preservacao-ambiental.html` |

- Cada card ganhou o texto **"Saiba mais →"** e efeito de hover.
- **Arquivos:** `index.html` (5 cards viraram `<a>`), `css/style.css` (`a.home-card`, `.home-card__cta`).
- 💡 **Ajustável:** se quiser outro destino para algum pilar, é só dizer.

#### 4. Home — título padronizado
- **Antes:** `Instituto S.E.R. Sagi | Transformação social em Praia do Sagi`
- **Depois:** `Início | Instituto S.E.R. Sagi — Transformação social em Praia do Sagi`
- **Motivo:** todas as outras páginas seguem o padrão `Nome da Página | Instituto S.E.R. Sagi`.
- **Arquivo:** `index.html`

#### 5. Ferramentas criadas (pasta `scripts/`)
| Script | Para que serve |
|---|---|
| `upload_r2.py` | Subir arquivo pro R2 / listar / apagar (`--list`, `--delete`, `--delete-prefix`) |
| `publicar.py` | **Subir + registrar no banco em 1 comando** (modo único e modo lote de pasta) |
| `_check_site.py` | Verifica páginas, logos, links e conexão do site |
| `_comparar_github.py` | Compara a pasta local com o repositório do GitHub (hash por arquivo) |
| `_sync_drive.py` | Sincroniza a pasta de trabalho com o backup no Google Drive |

#### 6. Documentação criada/atualizada (pasta `docs/`)
| Arquivo | Conteúdo |
|---|---|
| `pendencias.md` | Lista viva + resumo rápido no topo + item de manutenção pós-entrega |
| `troubleshooting-local.md` | CCleaner quebrou o Live Server (arquivos restaurados) + alternativa sem extensão |
| `infraestrutura-midias.md` | R2 + Supabase + ferramentas + segurança |
| `fluxo-importacao-midias.md` | Tutorial de como publicar fotos/vídeos |
| `supabase-schema.sql` | SQL das 7 tabelas e políticas RLS |

---

## 🧭 Estado dos dados

- **Bucket R2:** `midias-ser-sagi` — atualmente **só com as pastas vazias** (`fotos/`, `videos/`, `acervo/`, `docs/`). Nenhuma mídia real publicada ainda.
- **Supabase (tabela `arquivo`):** **vazia** (linhas de teste removidas). O Acervo exibe os 6 cards ilustrativos estáticos.
- **Consequência:** enquanto não houver fotos reais, o site mostra o conteúdo ilustrativo com badges — que é o comportamento esperado nesta fase.

---

## 🚦 O que falta (visão rápida)

1. **Fotos reais** (com autorização de imagem dos responsáveis) → usar `python scripts/publicar.py`
2. **Exportar o Instagram** `@s.e.r_sagi` para popular o acervo
3. **Domínio próprio** (`institutosersagi.org.br`) + e-mail institucional
4. **Definir o fluxo de alimentação** (WhatsApp / Drive compartilhado / painel)
5. **Galeria nas outras 5 páginas de ações** (só o Consultório tem hoje)

*(Detalhes e dependências em `docs/pendencias.md`.)*

---

## 🟢 Sessão 7 — rodapé + hub de Educação (14/09/2026)

### Rodapé (finalizado)
- **Cor de fundo:** `bg-slate-950` → testado `bg-leaf` (não aprovado) → **`bg-oceanDeep`** (azul-petróleo escuro, igual às CTAs). Aplicado nas 28 páginas.
- **Contato clicável:** endereço → Google Maps · e-mail → Gmail (`mail.google.com/mail/?view=cm`) · telefone → `tel:+5584986553747`.
- **Descrição encurtada** para "Transformação social em Praia do Sagi".
- **Redes:** Instagram · Facebook (`facebook.com` provisório) · YouTube (`youtube.com` provisório) · WhatsApp. ⏳ *Aguardando URLs definitivas de Facebook/YouTube do cliente.*
- **Crédito:** "Desenvolvido por: lthomassilver@gmail.com" (mailto). Removida a frase "Uma causa em prol da infância e da comunidade do Sagi."

### Educação (hub novo)
- `educacao.html` reescrita como **hub** (estilo do Esporte) com **4 cards**: Inglês, Espanhol, Informática, Sustentabilidade e Meio Ambiente.
- **4 sub-páginas criadas:** `ingles.html`, `espanhol.html`, `informatica.html`, `sustentabilidade.html` (cada uma com banner + descrição + "O que oferecemos" + CTA).
- `js/main.js`: as 4 novas páginas adicionadas a `acoesSub` (destaque no menu "Nossas Ações").
- Cards em **HTML estático** (convenção — Tailwind CDN não gera grade via JS).

---

## 🟢 Sessão 9 — página de Saúde + banner com imagem (17/09/2026)

### Renomeação
- `consultorio-odontologico.html` → **`saude.html`**. O nome "Saúde" fica **só no link/URL** — o conteúdo (título, H2, cards) segue "Consultório Odontológico".
- **36 links** atualizados em 32 páginas + `js/main.js`. Rename feito com `git mv` (preserva histórico).
- **Motivo:** "Consultório Odontológico" é apenas uma área da saúde — outras virão depois.

### Banner interno com imagem (novo padrão)
- Nova classe **`.banner-scrim`** em `css/style.css` — degradê diagonal `112deg` (escuro à esquerda → transparente à direita), mesmo efeito do hero da home.
- Estrutura do banner em **3 camadas**: `<img>` de fundo → `.banner-scrim` → conteúdo em `relative z-10`.
- **Aplicado somente na `saude.html`** (teste). Aprovado pelo Bimbord — replicar nas demais páginas internas quando quiser.
- Degradação graciosa: se a imagem não carregar, o gradiente do `.page-banner` aparece por baixo.

---

## 🟢 Sessão 10 — Seções do Drive, hierarquia, breadcrumb e cache (17/09/2026)

### 📁 Pastas de seção no Drive (mídia → site automático)
- Dentro de cada categoria, as **subpastas de seção** viram a coluna `secao` no Supabase: `saude/hero`, `saude/carrossel`, `saude/galeria`, `saude/imagem principal`.
- **Sobe só o que está dentro de uma pasta de seção**; arquivo solto na raiz da categoria é ignorado.
- SQL da coluna: `docs/supabase-add-secao.sql` (já executado). Detalhes em `docs/servidor-midias.md`.
- Publicação é **manual, acionada pelo Bimbord**: `python scripts/servidor_midias.py --publicar --autorizado`.
- ⚠️ **A legenda = nome do arquivo NO MOMENTO DE PUBLICAR.** Renomear depois (em `_publicados/`) não muda o site.

### 🎨 Página Saúde
- **Hero mais alto** (`banner-alto`), selo "Imagem ilustrativa" removido do card principal.
- **Carrossel horizontal** (`.carrossel`, CSS scroll-snap) com **setas** nas extremidades.
- **Galeria com lightbox**: clicar amplia, com setas, contador e `Esc`.
- Blocos no HTML: `data-secao="carrossel|galeria"` e `data-secao-img="hero|imagem principal"` — preenchidos por `loadSecoes()` (`js/main.js`).

### 🧭 Breadcrumb
- Faixa **fora do hero** (`.breadcrumb--claro`), com divisória: `Início › Nossas Ações › Saúde`.
- Dados estruturados `BreadcrumbList` (schema.org) no `<head>`.

### 🚀 Cache-busting (fim do "não apareceu a alteração")
- `css/style.css` e `js/*.js` agora carregam com `?v=N`.
- **Sempre que mexer em CSS/JS:** rodar `python scripts/bump_versao.py` e commitar junto.

### 🗂️ Hierarquia: AÇÕES → CATEGORIA → ÁREA → PÁGINA
- **`acoes.html`** virou o **mapa completo**: 5 categorias, cada uma com suas áreas **clicáveis** (link direto pra sub-página). Os cards deixaram de ser `<a>` (não pode ter `<a>` dentro de `<a>`) e viraram `<article>`.
- **Regra do hub:** categoria com **1 área não tem hub** (a página da categoria é a própria página do conteúdo); o hub nasce com **2+ áreas**.
  - Hoje com hub: **Esporte** (6 áreas) e **Educação** (4).
  - Sem hub (área única): **Saúde**, **Cultura**, **Preservação**.
- Home = vitrine (5 cards) · `acoes.html` = mapa · categoria = hub · sub-página = detalhe.

### 🧰 Ferramentas
- `scripts/bump_versao.py` — versiona CSS/JS (`--mostrar` só lê).
- `scripts/_checar_links.py` — confere links internos (hoje: **1121 links, 0 quebrados**).

---

## 🟢 Sessão 8 — Servidor de Mídias + ajuste na home (16/09/2026)

### Ajuste de texto (home)
- Botões do hero em `index.html`: "Conheça Nossos Projetos" → **"Conheça Nossas Ações"** · "Apoie" → **"Apoie Esse Projeto"**

### Servidor de Mídias (resolve o item 4 das pendências — fluxo de alimentação)
- **Fase 1:** pasta compartilhada **`Instituto SER Sagi - Midias`** no Google Drive do Bimbord (`Imagens\` / `Videos\` / `Documentos\` + LEIA-ME para a ONG), compartilhada com a ONG como **Editor**.
- **Fase 2:** pasta espelho **`Instituto SER Sagi - PARA O SITE`** (uma subpasta por categoria do site; **não** compartilhada) + script **`scripts/servidor_midias.py`** com `--status`, `--dry-run` e `--publicar`.
- Categoria vem do nome da pasta, título e data vêm do nome do arquivo, controle de duplicidade por hash, manifesto guardado no Drive.
- Teste real ponta a ponta: publicou, apareceu no R2 e no Supabase, deduplicou — e o teste foi **limpo** (tabela `arquivo` de volta a 0 linhas).
- Documentação: **`docs/servidor-midias.md`** (novo).

### Fotos reais publicadas no Acervo (3 primeiras)
- Publicadas pelo novo pipeline: **fachada do Instituto** (Esporte), **consultório odontológico** (Saúde), **placa da Aldeia Sagi Jacu** (Preservação) — ids **8, 9, 10**.
- Origem: `img/arquivo/` (imagens extraídas do PDF de apresentação). **Otimizadas antes de subir**: a fachada saiu de **6,10 MB para 0,22 MB** (JPEG, 1600px).
- Títulos e descrições foram refinados direto no banco (a anon key não edita — usada a `service_role` local).

### ⚠️ Correção estrutural no Acervo (bug pego no teste)
- **Problema:** ao entrar o primeiro registro real, o `renderArchive` substituía **todo** o conteúdo do container — e os **6 cards de categoria** (links para `acervo-*.html`) desapareciam da página. Confirmado no DOM: zero links.
- **Correção:** os cards de categoria agora vivem em `data-render="archive-categorias"` (o JS não toca) e a grade de registros reais ganhou seção própria (`#archive-registros` + `data-render="archive"`), oculta quando não há fotos. Os filtros foram para junto dos registros.
- **Regra para futuras edições:** nunca colocar conteúdo estático dentro de um `data-render="..."` que o JS reescreve.
- Verificado no browser: 6 links de categoria no DOM · 3 fotos reais carregando · filtro "Saúde" reduz para 1 card · `renderArchive([])` esconde a seção.

### Pendente nesta frente
- Triagem das outras ~62 imagens de `img/arquivo/` (lote misto: foto boa + print de obra/baixa qualidade) antes de qualquer publicação.
- **Não usar** fotos com pessoa identificável (ex.: o paciente na cadeira odontológica).


### ⚠️ Para lembrar (não repetir o erro)
- A **anon key do Supabase não apaga nem edita** — `DELETE`/`PATCH` devolvem 200/204 **sem efeito**. Só **service_role** (local) ou **Table Editor** resolvem.

### Arquivos mexidos nesta sessão (para não conflitar com o Kilo Code)
`index.html` · `scripts/_check_site.py` · `scripts/servidor_midias.py` (novo) · `docs/servidor-midias.md` (novo) · `docs/infraestrutura-midias.md` · `docs/pendencias.md`

---

## Sessão 11 — 17 e 18/09 · Padrão replicado + Home em pastas + Depoimentos

Pedido que abriu a sessão: *"analise as outras páginas para que possamos replicar esse trabalho"* — o padrão da página **Saúde** (hero com imagem, seções do Drive, breadcrumb).
Decisão de método: **fases, uma por vez, com aprovação a cada fim**.

### Fase 1 — Breadcrumb em 31 páginas
- Faixa **fora do hero** (`.breadcrumb--claro`), formato `Início › Nossas Ações › Saúde`.
- Cada página recebeu também **dados estruturados `BreadcrumbList`** (SEO).
- `lei-incentivo.html` usa banner `hero-pattern` (não `page-banner`) — precisou de script próprio.

### Fase 2 — Seções em caminho (`categoria/pagina/secao`)
- `servidor_midias.py` passou a fazer **varredura recursiva**: qualquer subpasta com mídia é uma seção, e o caminho relativo vira a coluna `secao` (`esporte/volei/hero`).
- `js/main.js` ganhou **`data-pagina`** (junto de `data-secao`) — o JS monta `pagina/secao`.
- Testado: scanner achou `[esporte/volei/hero]`; consultas `Esporte/volei/hero` e `Saúde/carrossel` responderam HTTP 200.

### Fases 3 e 4a — Hero com imagem
- **4 categorias** (esporte, educacao, cultura, preservação) e **11 áreas** (7 de esporte + 4 de educação).
- Estrutura: banner mais alto + `<img>` de fundo + `.banner-scrim` + conteúdo com `relative z-10`.
- Imagem de reserva ilustrativa até existir foto real na pasta correspondente.

### Estrutura do Drive padronizada (decisão do Bimbord: "nomes técnicos" + "meu estilo")
- Pastas em **minúsculo, sem acento, com hífen** = nome da página.
- **Uma pasta por componente** da página (`hero`, `numeros`, `pilares`, `cards-modalidades`, `galeria`).
- Removidas 11 pastas antigas (vazias) com nomes naturais (`Vôlei`, `Dança`…) e criada a estrutura-alvo.
- Guia para o cliente na raiz da pasta de mídia: **`LEIA-ME - estrutura de pastas.txt`**.

### Fase 5 — Home alimentada por pastas
- **Parte A** — `home/hero` (0 fotos = slides locais · 1 = imagem única · 2+ = slideshow) e `home/joia-da-coroa`.
- **Parte B** — `home/pilares` (5), `home/numeros` (6) e `home/como-ajudar` (3): o **nome do arquivo é a chave** do card (`data-secao-chave` + `normalizarChave()`, que ignora acento/maiúscula).
- **Parte C** — depoimentos com **mensagem + imagem/vídeo + legenda**; página nova `depoimentos.html`; botão na home; link no menu e no rodapé das **33 páginas**; `scripts/cadastrar.py`.
- Card de depoimento tem fallback em tudo: sem mídia, sem legenda ou sem registro, ele não quebra.

### Fases 4b e 6 — fechando o padrão em todo o site
- **4b:** carrossel + galeria nas **11 páginas de área** (decisão do Bimbord: *"já deixar tudo de pé, as fotos virão depois só para alimentar"*). Nascem vazias, com aviso amigável. O aviso antigo (`"Nenhuma imagem publicada nesta secao ainda."`) foi reescrito, com acento correto.
- **6:** hero com imagem nas **15 páginas restantes** (6 institucional + 2 ações + 7 acervo), incluindo `lei-incentivo.html`, que usa `hero-pattern` em vez de `page-banner` e precisou de tratamento próprio.
- **Resultado: 32 das 33 páginas com hero + imagem** (a home tem o hero próprio, com slideshow) · 32 com breadcrumb · 33 com seções do Drive · **0 páginas vazias**.
- Pastas novas: `institucional/<página>/hero`, `acoes/hero` + `acoes/acoes-solidarias/hero`, `acervo/hero` + `acervo/<página>/hero`. Categorias `institucional`, `acervo` e `acoes` adicionadas ao `publicar.py`.
- QA: `scripts/_teste_fase4b.py` varre o HTML e confere **as 57 seções** (blocos + imagens únicas) contra o banco — 57 OK, 0 erro.

### Scripts de admin criados (service_role local)
- `scripts/supabase_admin.py` — lê a chave de `C:/Users/PRE-IMPRESSOR/R2/.supabase-sagi.env` (fora do repo).
- `scripts/cadastrar.py` — cadastra depoimentos/parceiros (`--testar-chave`, `--listar`).
- `scripts/excluir.py` — apaga registros com **conferência depois** (`--listar`, `--ids`, `--definitivo`).

### ⚠️ Lições desta sessão (não repetir)
- **RLS devolve 204 mesmo bloqueando.** `PATCH`, `DELETE` (e `INSERT` bloqueado) respondem **HTTP 204/201 sem erro**, com 0 linhas afetadas. **Sempre reler o registro** depois de gravar.
- **Mapa de permissões da anon key:** `arquivo` e `contatos` **inserem**; `depoimentos` e `parceiros` **não** (`42501`). Por isso os scripts de cadastro usam a `service_role` local.
- **`contatos` permite INSERT e não permite SELECT** — o registro existe mas não aparece na consulta (privacidade correta).
- **Teste que publica/insere suja o banco.** Validar a lógica **fora do site** antes: Python repetindo a consulta + o casamento de chaves (`scripts/_teste_parteB.py`) e **Node rodando a própria função do `main.js`** (`scripts/_teste_card_depoimento.js`).
- **Windows não distingue maiúscula de minúscula** no caminho: `home/Depoimentos` e `home/depoimentos` são a mesma pasta — ao "remover a antiga" a nova também sai.

### Ferramentas de QA que ficaram
`scripts/_checar_links.py` (links internos) · `scripts/_auditoria.py` (raio-X do padrão por página) · `scripts/bump_versao.py` (cache-busting) · `scripts/_teste_parteB.py` · `scripts/_teste_card_depoimento.js` · `scripts/_teste_fase5C_completo.py`

### Arquivos mexidos nesta sessão
33 páginas `.html` (inclui **`depoimentos.html`** nova) · `css/style.css` · `js/main.js` · `js/hero.js` · `scripts/servidor_midias.py` · `scripts/publicar.py` · `scripts/supabase_admin.py` (novo) · `scripts/cadastrar.py` (novo) · `scripts/excluir.py` (novo) · `docs/pendencias.md` · `docs/supabase-add-depoimentos.sql` (novo) · `docs/sql-limpar-teste-home.sql`


---

## Sessão 12 — 18/09 · Menu com dropdown, página da Jóia da Coroa e prontidão para upload

### Menu com dropdown (34 páginas)
- 7 itens no topo: `Início · Quem Somos ▾ · Nossas Ações ▾ · Acervo ▾ · Jóia da Coroa · Como Ajudar · Institucional ▾`
- Desktop: abre no **hover** e no **clique**; `Esc` e clique-fora fecham; o agrupador fica azul quando uma página filha está ativa
- Mobile: **acordeão**; os botões **Seja Parceiro** e **Doe Agora** passaram a existir no menu do celular (antes só existiam em telas largas)
- "Ver todas as ações" e "Acervo completo" **fecham as listas**, com traço de separação

### Página nova: `joia-da-coroa.html`
- Conteúdo **100% do PDF oficial** (páginas 4, 7, 10, 13, 16, 23, 24, 26): citação oficial, números, 10 cards de modalidade (linkam para as páginas), estruturas, carrossel/galeria e CTA de captação
- Ligada na home (card de número + título do card) e no rodapé das 34 páginas

### Topo em telas médias — **medido no navegador**
- Em 1024px faltavam ~153px para os botões CTA caberem; compactado (menu, botões e logo) na faixa 1024–1279px → cabem de 1024 a 1600
- **Bug antigo achado ao medir:** o e-mail do rodapé estourava 38px em 1024px (corrigido com `overflow-wrap: anywhere`)

### Ajustes de texto na home (pedido do Bimbord)
- Card de número: "Projeto principal" → **Jóia da Coroa** / "crianças tendo suas vidas transformadas"
- Removidos: selo "Conteúdo ilustrativo" (depoimentos e parceiros) e o rótulo "Chamada para ação"
- Legendas novas em depoimentos, parceiros e chamada para ação
- ⚠️ **Decisão do Bimbord:** o conteúdo ilustrativo (3 depoimentos e 4 parceiros fictícios) fica no ar até o cliente mandar o material real. Quando o primeiro registro real for cadastrado, os fictícios saem sozinhos.

### Prontidão para upload
- `scripts/_prontidao_upload.py` compara **os slots do site** com **as pastas do Drive**: **64 de 64** ✅ (cobre também os cards com chave da home)
- Guia para o cliente: **`COMO SUBIR AS MIDIAS - passo a passo.txt`** (raiz da pasta de mídia) + cópia em `docs/como-subir-midias.md`
- Teste da esteira: scanner sem pendências ✅ · cadastro vazio ✅ · chave de admin ✅

### Lição da sessão
- **Medir no navegador antes de estimar layout.** Em 1024px a conta só fechou depois de medir elemento por elemento (`getBoundingClientRect`) — e foi medindo que apareceu o transbordo antigo do rodapé.

---

## Sessão 13 — 18/09 · Ficha dos cards (fim do "texto num lugar, foto noutro")

### O problema que o Bimbord apontou
A foto morava na pasta do Drive, mas nome/perfil/texto moravam no código
(`js/main.js`). Trocar a foto não trocava o nome, e o site ligava imagem e card
"adivinhando" pelo nome do arquivo. Ele resumiu bem: *"a imagem se trabalha de
um lado, mas a legenda é em outro lado"*.

### A solução: ficha.txt na pasta
- `scripts/fichas.py` — lê o `ficha.txt` de cada pasta e sincroniza com o banco
  - nome que existe -> atualiza | nome novo -> insere | nome que sumiu -> soft delete
  - resolve `foto: arquivo.jpg` para a URL do R2 e grava em `imagem_url`/`logo_url`
    (ligação EXPLÍCITA: o site não adivinha mais nada)
  - a ordem dos blocos na ficha vira a ordem dos cards no site (`ordem`)
- `home/depoimentos/ficha.txt` e `home/parceiros/ficha.txt` criadas já preenchidas
- Guia reescrito: "COMO SUBIR AS MIDIAS - passo a passo.txt" (Drive + docs/)

### Ajustes visuais pedidos
- Removida a etiqueta "Foto"/"Vídeo" sobre a imagem (`home-quote__selo`) — artificial
- O avatar de inicial ("A" ao lado de "Ana Paula") agora só aparece quando o card
  NÃO tem foto

### Verificação
- Teste real: mudei "Mãe" -> "Mãe do aluno" na ficha, rodei `--publicar` e o site
  mostrou a mudança (`data-ilustrativo="false"`, ou seja, veio do banco). Depois desfiz.
- 7 cards (3 depoimentos + 4 parceiros) renderizando com foto, sem avatar e sem selo

### Lição
- **Conteúdo de card não pode viver em dois lugares.** Se a foto está na pasta e o
  texto no código, o usuário vai mexer num e estranhar que o outro não mudou.
  Guarde os dois juntos e amarre a ligação explicitamente (não por nome "adivinhado").

## Sessão 14 — 17/11 · Mapa de localização na página de Contato

### O que foi feito
- `contato.html` ganhou a seção **"Onde estamos"** (logo abaixo do formulário):
  mapa do Google incorporado em `<iframe>` + card com endereço, observação sobre
  visitas e dois botões — **Abrir no Google Maps** e **Traçar rota**.
- **Sem chave de API:** usa `https://maps.google.com/maps?q=<endereço>&output=embed`,
  o embed clássico. Nada de `maps/embed/v1` (esse exige chave e faturamento).
- Consulta usada: `Praia do Sagi, 121 - Sagi, Baía Formosa - RN` (mesmo endereço
  que já estava no card de canais). `z=16`, `hl=pt-BR`, `loading="lazy"` e
  `title` descritivo (acessibilidade).
- Removida a **imagem falsa** que ficava no card "Canais institucionais"
  (`loremflickr/map,beach,location` + selo "Imagem ilustrativa") — fazia um
  mapa fictício conviver com o mapa real.
- Corrigido o JSON-LD `BreadcrumbList`: o item "Contato" apontava para a home.
- Adicionado JSON-LD `NGO` com nome, e-mail, telefone, endereço e `hasMap`.

### Limite conhecido (importante)
- O Google **não tem o prédio do Instituto geocodificado**: a consulta por
  endereço cai no centro da vila de Sagi (aparecem "Praia do Sagi",
  "R. da Praia" etc.) e não num pin exato do número 121.
- **Para o pin exato:** mandar o ponto no mapa (latitude/longitude) ou o link do
  local no Google Maps. Troca em 1 linha — basta substituir o `q=` do iframe por
  `loc:LAT,LON` e replicar no `hasMap` e no botão "Traçar rota".

### Verificação
- Testado no servidor local (`python -m http.server 8765`) em 764px e 1440px:
  mapa carrega, pin e ruas visíveis, duas colunas equilibradas no desktop e
  empilhado no mobile, texto sem sobreposição.
- JSON-LD validado com `json.loads` (2 blocos OK).

### Lição
- Embed de mapa **não precisa de chave**: `output=embed` resolve. A variante
  `google.com/maps/embed?pb=` redirecionada na barra de endereço **só funciona
  dentro de `<iframe>`** — se você abrir a URL direto no navegador aparece
  "The Google Maps Embed API must be used in an iframe" e parece erro.

## Sessão 15 — 02/12 · Keep-alive do Supabase + domínio oficial

### Keep-alive (corrige a pausa por inatividade)
- O Supabase free tier pausa o projeto após ~7 dias sem atividade; ao pausar, o
  subdomínio sai do DNS e o site fica sem fotos (home chegou a 15/17 imagens vazias).
- Criado `.github/workflows/supabase-keepalive.yml`: a cada **2 dias** (cron
  `0 9 */2 * *`) faz `GET /rest/v1/arquivo?select=id&limit=1` com a anon key lida
  do próprio `js/main.js` (sem guardar segredo novo). Se a resposta não for 200,
  o job falha e o GitHub manda e-mail.
- O GitHub desliga cron de repo sem atividade por 60 dias → o workflow faz um
  commit vazio no dia 1 de cada mês para manter o agendamento vivo.
- Verificado: workflow `active` na API do GitHub; `select=id&limit=1` retorna 200.

### Domínio
- **`sersagi.org.br` já é do Instituto** (CNPJ 57.469.575/0001-75, admin Marco
  Antônio Gomes Nogueira), pago até 2033, zona vazia no DNS do registro.br.
  Não precisa comprar domínio.
- Passo a passo e registros a colar: `docs/dominio-sersagi.md`.
- **Não** criar o arquivo `CNAME` no repo antes do DNS estar no ar (quebraria o
  github.io). Depois do DNS: CNAME → Custom domain → Enforce HTTPS → trocar as
  URLs canônicas/OG/JSON-LD das páginas.
