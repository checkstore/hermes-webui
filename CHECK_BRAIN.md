# Este fork no projeto Check Brain

Este é o **hermes-webui** da Check — uma das **interfaces** do **Check Brain** (assistente de IA que opera a loja do cliente conversando). Personalize aqui (tema, branding, layout, features) e faça deploy no ambiente do agente.

## Onde isso roda
- O agente é o **Hermes Agent** num **sandbox Daytona** (`hermes-manager`), modelo **Gemini 3.5 Flash (high)**, persona **Check Brain**, com **Shopify** (skill+MCP) e **Higgsfield** (imagem/vídeo) conectados.
- Este webui roda **dentro do sandbox** em `/root/hermes-webui`, servindo na **porta 8787**, **passwordless** (a auth é a signed URL do portal), com `HERMES_WEBUI_AGENT_DIR=/root/hermes-agent` e `HERMES_HOME=/root/.hermes`, lançado por `ctl.sh start`.
- É exposto ao usuário pelo **portal** (Railway): login → acorda o sandbox → signed URL.
- Existe também o **Open WebUI** (no Railway) como interface principal; este hermes-webui é a alternativa (3 painéis, mobile/PWA-capable, integrada ao Hermes local).

## Como aplicar suas mudanças no ambiente
Depois de editar e **push** neste fork, atualize a cópia que roda no sandbox:
```bash
# dentro do sandbox hermes-manager:
cd /root/hermes-webui && git pull && HERMES_HOME=/root/.hermes ./ctl.sh restart
```
(Quem opera o sandbox roda isso via o tooling Daytona — peça o `git pull && ctl.sh restart` ao concluir.)

## Identidade visual (default)
- **theme=`light` + skin=`check`** (Polaris admin — chrome cinza, cards brancos, primário quase-preto; IA em lilás).
- Spec: [`docs/CHECK-DESIGN-SYSTEM.md`](docs/CHECK-DESIGN-SYSTEM.md).
- `bot_name` default: `Check Brain`; locale default: `pt`.

## Guias úteis deste repo
`ARCHITECTURE.md`, `docs/CHECK-DESIGN-SYSTEM.md`, `THEMES.md` (temas/skins via CSS custom properties), `api/auth.py` (auth — hoje desligada no Check Brain).

## Projeto completo
Visão, arquitetura e desafios: repo **`checkstore/hermes-brain`** (`VISION.md`, `STATUS.md`).
