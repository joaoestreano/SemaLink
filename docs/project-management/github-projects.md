# GitHub Projects — SemaLink

## Project

Nome: **SemaLink — Desenvolvimento**

Descrição: planejamento e acompanhamento de requisitos, firmware, protocolo, backend, simulador, frontend, integração e entrega.

## Campos

| Campo | Tipo | Valores |
|---|---|---|
| Status | Single select | Backlog, Ready, In Progress, In Review, Done |
| Priority | Single select | P0, P1, P2, P3 |
| Type | Single select | Epic, Feature, Task, Bug, Documentation |
| Epic | Text ou Issue relation | EP01–EP10 |
| Sprint | Single select | Sprint 0–6 |
| Area | Single select | Product, Firmware, Protocol, Backend, Simulator, Frontend, DevOps, QA |

## Views

1. **Board:** agrupado por Status.
2. **Backlog:** itens não concluídos, ordenados por Priority.
3. **Roadmap:** agrupado por Sprint.
4. **Epics:** agrupado por Epic.
5. **Firmware & Protocol:** filtro por Area.
6. **Release:** itens associados à entrega MVP.

## Hierarquia

Cada épico é uma Issue principal e as tarefas relacionadas devem ser adicionadas como sub-issues. A coluna Epic no Project também permite filtragem e agrupamento.

## Convenção

- Issues independentes e pequenas.
- Títulos com código: `SL-001 — ...`.
- Critérios de aceitação objetivos.
- Cada tarefa vinculada a um épico.
- Não marcar como Done antes de cumprir os critérios.
- Tarefas de documentação inicial entram em Sprint 0.
