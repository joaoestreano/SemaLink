# ADR-001 — Arquitetura distribuída com autonomia local

- **Status:** Aceita
- **Contexto:** a execução do ciclo não deve depender da conectividade com a plataforma.
- **Decisão:** cada controlador executa localmente sua máquina de estados; a plataforma supervisiona e configura.
- **Consequências:** maior independência local; exige sincronização e observabilidade.
