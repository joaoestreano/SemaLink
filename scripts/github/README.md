# GitHub bootstrap

O arquivo `backlog.csv` contém a estrutura inicial dos épicos e tarefas para criação no GitHub.

## Configuração manual recomendada

1. Crie o repositório `sema-link` como Private.
2. Faça o primeiro push do scaffold.
3. Crie as labels listadas em `labels.csv`.
4. Crie o Project `SemaLink — Desenvolvimento`.
5. Configure os campos e views conforme `docs/project-management/github-projects.md`.
6. Importe as Issues do `backlog.csv` usando GitHub CLI ou ferramenta de importação.
7. Crie os épicos como Issues principais e vincule as tarefas como sub-issues.
8. Configure proteção de `main` e PR obrigatório para integração.

Os scripts não criam automaticamente regras de proteção ou permissões de repositório; essas configurações devem ser revisadas na interface do GitHub.
