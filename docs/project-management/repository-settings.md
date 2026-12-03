# Configuração do GitHub

## Repositório

- Nome: `sema-link`
- Visibilidade inicial: Private
- Default branch: `main`
- Description: Plataforma experimental IoT para gerenciamento distribuído de semáforos com ESP32, RS-485, simuladores e dashboard web.
- Topics: `iot`, `esp32`, `rs485`, `smart-city`, `traffic-management`, `react`, `typescript`, `embedded-systems`

## Branches

- `main`: estável.
- `develop`: integração contínua do trabalho.

Proteja `main`:
- Require a pull request before merging.
- Require status checks when workflows estiverem implementados.
- Require conversation resolution.
- Block force pushes.
- Block branch deletion.

Proteja `develop` quando houver colaboradores:
- Pull request obrigatório.
- CI verde.
- Sem force push.

## GitHub Projects

Crie Project: `SemaLink — Desenvolvimento`.

Campos:
- Status: Backlog, Ready, In Progress, In Review, Done.
- Priority: P0, P1, P2, P3.
- Type: Epic, Feature, Task, Bug, Documentation.
- Epic: relação com Issue-pai ou texto EP01–EP10.
- Sprint: Sprint 0–6.
- Area: Product, Firmware, Protocol, Backend, Simulator, Frontend, DevOps, QA, Security.

Views:
- Board por Status.
- Backlog filtrado por Status != Done.
- Roadmap agrupado por Sprint.
- Epics agrupado por Epic.
- Firmware & Protocol filtrado por Area.
- MVP Release filtrado por Sprint 6 ou milestone.

## Milestones

Criar milestones conforme `scripts/github/milestones.csv`.

## Labels

Criar labels conforme `scripts/github/labels.csv`.

## Importação

1. Criar labels e milestones.
2. Criar as Issues usando `python scripts/github/import_issues.py` após definir `GH_REPO=OWNER/sema-link`.
3. Adicionar todas as Issues ao Project.
4. Criar relação de sub-issues: cada SL-* deve ser vinculada ao EP correspondente.
5. Definir Sprint, Priority, Type, Area e Status nos campos do Project.
6. Confirmar os itens SL-001, SL-002 e SL-003 antes de marcar como Done no GitHub.

Nota: a importação cria Issues e não cria o Project nem configura automaticamente os campos e views. Isso exige permissões e configuração no GitHub.
