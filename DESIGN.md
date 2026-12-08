# Design System — Painel do Diário Oficial (Prefeitura de São Cristóvão/SE)

Fonte de verdade visual extraída integralmente do **Manual de Uso da Marca — Prefeitura de São Cristóvão 2025** (PDF oficial), combinada à direção operacional `framed-sheet` (`design-taste-frontend`, seed `1056955898`) e ao piso técnico `impeccable` (modo `Operate`).

---

## 1. Paleta Institucional (Manual 2025, p. 2 e p. 4)

### Cores oficiais da marca

| Papel oficial | HEX | RGB | Uso na interface | Contraste WCAG |
| --- | --- | --- | --- | --- |
| Azul Institucional (Primária) | `#2C47B7` | `44, 71, 183` | Ação primária, série principal dos gráficos, aba ativa, links em fundo claro | `8.57:1` sobre `#FFFFFF` (AAA) |
| Laranja Institucional | `#FF6D00` | `255, 109, 0` | Faixa cromática oficial (50%) e destaque não textual; para texto usar `#B54700` | `#B54700` sobre `#FFFFFF`: `5.48:1` (AA) |
| Amarelo Institucional | `#FFF800` | `255, 248, 0` | Faixa cromática oficial (35%); nunca usado como texto em fundo claro | `#8A6100` para avisos: `5.32:1` (AA) |
| Ciano Institucional | `#00EDFF` | `0, 237, 255` | Faixa cromática oficial (15%); para texto/ícones em fundo claro usar `#006880` | `#006880` sobre `#FFFFFF`: `6.14:1` (AA) |

### Superfícies e neutros (Modo Claro — `framed-sheet`)

| Token | HEX | Uso |
| --- | --- | --- |
| Ground (Canvas) | `#FFFFFF` | Área principal de leitura, tabelas e gráficos |
| Frame (Sidebar) | `#F3F5FB` | Barra lateral tintada a partir de `#2C47B7` (baixa saturação) |
| Surface secundária | `#F5F7FC` | Inputs, cabeçalhos de tabela e estados sutis |
| Borda hairline | `#DCE2F0` | Contornos de containers e divisores de tabela (`1px`, sem sombra) |
| Texto principal (Ink) | `#141B34` | Títulos, valores numéricos e texto corrido (`>16:1` sobre `#FFFFFF`) |
| Texto secundário | `#4A5578` | Rótulos auxiliares, metadados e legendas (`7.1:1` sobre `#FFFFFF`) |

### Superfícies e neutros (Modo Escuro — suporte dual nativo)

| Token | HEX | Uso |
| --- | --- | --- |
| Ground (Canvas) | `#0E1326` | Área principal escura |
| Frame (Sidebar) | `#0A0F1F` | Barra lateral escura |
| Surface secundária | `#161E3A` | Containers e controles |
| Borda hairline | `#28345E` | Contornos discretos |
| Texto principal | `#F4F6FC` | Texto e valores |
| Ação primária | `#4C6AE6` | Botões primários (`4.6:1` com texto branco — WCAG AA) |
| Links | `#93ADFF` | Links e foco em fundo escuro (`>8:1`) |

### Estados semânticos (WCAG AA)

| Estado / Natureza do ato | Cor base (Light) | Fundo tintado (Light) | Texto (Light) |
| --- | --- | --- | --- |
| Nomeação (`green`) | `#0F7652` | `#E6F6EF` | `#0B5A3E` |
| Exoneração (`red`) | `#C42525` | `#FEECEC` | `#991B1B` |
| Outro ato / Institucional (`blue`) | `#2C47B7` | `#E8EDFB` | `#1F3591` |
| Alerta (`orange`) | `#B54700` | `#FFF1E6` | `#8A3500` |
| Neutro (`gray`) | `#5A6582` | `#EEF1F7` | `#343D56` |

---

## 2. Tipografia (Manual 2025, p. 5 e p. 22)

- **Manual oficial:** `ITC Avant Garde Gothic` (display) e `Gotham Family` (texto institucional).
- **Substituição web documentada (Google Fonts, licença aberta):**
  - **Títulos (`headingFont`):** `Montserrat` (pesos `600`, `700`, `800`) — equivalente geométrica fiel à família Gotham.
  - **Interface e dados (`font`):** `Plus Jakarta Sans` (pesos `400`, `500`, `600`, `700`) — sans-serif geométrica de alta legibilidade em 13–14px e tabelas densas.
  - **Código / trechos oficiais (`codeFont`):** `JetBrains Mono` (pesos `400`, `500`) — restrita a `st.code` (trecho bruto do Diário Oficial e pré-visualização Markdown).

---

## 3. Brasão, Logotipo e Grafismo (Manual 2025, p. 2, 3 e 6)

- **Ativos oficiais utilizados (sem modificação ou distorção):**
  - `assets/logo-prefeitura-azul.png` — aplicado sobre superfícies claras (sidebar light e tela de login light).
  - `assets/logo-prefeitura-branco.png` — aplicado exclusivamente sobre superfícies escuras (sidebar dark e tela de login dark).
  - `assets/icone-prefeitura.png` — favicon da aplicação.
- **Faixa cromática institucional:** barra horizontal de `3px` nas proporções oficiais da marca (`#FF6D00` 50%, `#FFF800` 35%, `#00EDFF` 15%), aplicada como assinatura discreta na base da marca (sidebar e login).

---

## 4. Diretrizes de Interface (`Operate` + `framed-sheet`)

- **Cor nos dados, chrome silencioso:** menos de 5% de pixels cromáticos no chrome; azul `#2C47B7` concentrado na ação primária, série principal e aba ativa.
- **KPIs diretos:** valores numéricos limpos sem sparklines nem ícones decorativos em caixas coloridas; deltas apenas quando há base comparativa real; zeros exibidos como neutros.
- **Gráficos limpos:** sem gradientes, sem sombras, sem roxo/índigo; uma pergunta por gráfico.
- **Redação institucional:** português direto e funcional, sem saudações, sem jargão promocional, sem explicações óbvias e sem duplicação de métricas.
