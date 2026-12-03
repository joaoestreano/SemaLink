# Guia de Desenvolvimento

## Branches

- `main`: estável.
- `develop`: integração.
- `feature/*`: funcionalidades.
- `fix/*`: correções.
- `docs/*`: documentação.
- `refactor/*`: refatorações.

## Commits

Adotar Conventional Commits:

`<type>(<scope>): <description>`

Tipos: feat, fix, docs, refactor, test, chore, ci, build, perf.

## Pull Requests

- PRs de feature e fix devem ter como destino `develop`.
- PR deve referenciar Issue.
- CI deve passar.
- Alterações de protocolo, banco ou arquitetura devem atualizar documentação.
- Revisão obrigatória antes de merge, quando houver colaboradores.

## Qualidade

- TypeScript strict.
- Lint e format configurados por aplicação.
- Testes unitários e de integração.
- Segredos apenas em variáveis de ambiente.
- Não versionar arquivos `.env`.
