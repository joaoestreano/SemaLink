# ADR-003 — RS-485 multidrop

- **Status:** Aceita
- **Contexto:** o projeto precisa explorar comunicação cabeada com múltiplos nós.
- **Decisão:** adotar barramento RS-485 multidrop, com gateway controlando o acesso ao meio.
- **Consequências:** exige transceptores, terminação, polarização, endereçamento e protocolo próprio. Não implica retransmissão entre ESP32.
