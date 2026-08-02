# Design System — Plataforma Check (WebUI)

Documento portátil da identidade visual Check, adaptado ao **Hermes WebUI**
(vanilla CSS/JS — sem Tailwind, shadcn ou Recharts). Base conceitual: Shopify
Polaris (admin de e-commerce).

No fork Check Brain, o default do produto é **`theme=light` + `skin=check`**.
A skin é opt-in via `data-skin="check"`; o default do sandbox aplica essa skin
automaticamente.

Fonte canônica dos tokens: este arquivo. Implementação: `static/style.css`
(`:root[data-skin="check"]` / `:root.dark[data-skin="check"]`).

## Princípios

1. **Chrome cinza, conteúdo branco.** Fundo do app `#F1F1F1`; conteúdo real em
   cards brancos. Nunca fundo branco de página inteira.
2. **Neutro primeiro.** Primário = quase-preto (`#303030`). Cor só em estados,
   dados e voz da IA (lilás `--ai-*`).
3. **Densidade de admin.** Tipografia 12/13px, `tabular-nums` em valores.
4. **Tokens semânticos.** Preferir variáveis Check / bridge Hermes; evitar
   hex soltos em componentes novos.
5. **Sombras quase inexistentes.** `0 1px 0 rgba(0,0,0,.04)` + borda 1px.
6. **Movimento discreto.** 120–200ms em `background-color`, `color`, `box-shadow`.

## Defaults do produto (Check Brain)

| Setting | Valor |
|---|---|
| `theme` | `light` |
| `skin` | `check` |
| `bot_name` | `Check Brain` (override: `HERMES_WEBUI_BOT_NAME`) |
| `language` | `pt` |

## Tokens (HSL) → bridge Hermes

A skin define tokens Check em HSL e mapeia para as vars legadas do WebUI
(`--bg`, `--sidebar`, `--accent`, `--text`, `--surface`, …).

| Check | Light | Dark |
|---|---|---|
| `--background` / `--bg` | `0 0% 94.5%` (`#F1F1F1`) | `0 0% 7%` |
| `--card` / `--surface` | `0 0% 100%` | `0 0% 10%` |
| `--foreground` / `--text` | `0 0% 19%` (`#303030`) | `0 0% 98%` |
| `--primary` / `--accent` | `0 0% 19%` | `131 99% 44%` (verde-neon) |
| `--sidebar-background` | `0 0% 92.2%` (`#EBEBEB`) | `0 0% 10%` |
| `--ai-surface` | `250 60% 97%` | `250 30% 12%` |
| `--border` | `0 0% 88%` | `0 0% 20%` |

## Tipografia

- Família: **Inter** (carregada no `index.html`).
- Body: 13px / weight 450 / letter-spacing `-0.005em`.
- Labels: 12px / 500.
- Sem serif.

## Shell (S2)

- App chrome: `--background` (`#F1F1F1`); sem página branca full-bleed.
- Rail expandida (≥641px): ~220px, labels via `data-tooltip`, item ativo
  branco + `shadow-polaris` (assinatura nav Polaris).
- Sidebar de sessões: chrome `#EBEBEB`, sem borda à direita.
- Main (`#mainChat.main-view`): card branco raio 12px sobre o chrome.
- Empty state denso (admin): título 18px, sem hero/logo dourado Hermes.
- Mensagens do assistente / activity: família `--ai-*` (nunca a primária).
- Bolha do usuário: `primary` / `primary-foreground`.

## Checklist do agente

- [ ] Inter carregada; body ~13px / 450.
- [ ] Fundo app cinza `#F1F1F1`; conteúdo em cards brancos raio 12px.
- [ ] Primário quase-preto no claro; verde-neon no escuro.
- [ ] Sidebar `#EBEBEB`; item ativo branco com sombra suave.
- [ ] Superfícies de IA em lilás (`--ai-*`).
- [ ] Default do produto: `light` + `check`.
- [ ] Contraste verificado nos dois temas.

## Fora de escopo neste WebUI

- Componentes React/shadcn, Tailwind `bg-primary`, Recharts.
- KPI/dashboard charts da plataforma admin (só se houver painel de dados).
- Gating por JWT/role (fase posterior; ver planejamento em `CHECK_BRAIN.md`).
