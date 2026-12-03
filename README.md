# SemaLink

**Sistema Inteligente de Gerenciamento de Semáforos**

Plataforma experimental IoT para gerenciamento e monitoramento distribuído de cruzamentos, com controladores ESP32 autônomos, comunicação RS-485, simuladores e dashboard web.

> **Aviso:** projeto acadêmico e experimental. Não é certificado nem destinado ao controle de tráfego real. O protótipo utiliza exclusivamente LEDs de baixa tensão em bancada.

## Visão geral

O SemaLink combina uma plataforma web central com controladores locais independentes. A plataforma supervisiona dispositivos, consulta estados, envia configurações permitidas e registra eventos. Cada controlador executa sua própria máquina de estados, sem depender de conexão contínua com a central.

### Decisões principais

| Tema | Decisão |
|---|---|
| Arquitetura | Distribuída, modular e híbrida |
| Controlador | ESP32 |
| Rede física futura | RS-485 multidrop |
| Protótipo inicial | USB Serial + um ESP32 físico |
| Escopo de demonstração | Um controlador físico e múltiplos virtuais |
| Frontend | React + TypeScript + Vite |
| Backend | Node.js + Express + TypeScript |
| Persistência | PostgreSQL + Prisma |
| Atualização em tempo real | WebSocket |
| Firmware | C++ / PlatformIO / Arduino framework |
| Protocolo | SLP — SemaLink Protocol (a especificar) |

## Objetivos

- Gerenciar cruzamentos e controladores.
- Executar ciclos de sinalização localmente.
- Monitorar estados e conectividade.
- Configurar parâmetros permitidos remotamente.
- Simular múltiplos controladores.
- Experimentar comunicação serial e RS-485.
- Registrar comandos, eventos e auditoria.

## Escopo do MVP

1. Firmware demonstrativo para um ESP32.
2. Comunicação USB Serial com o backend.
3. Simulador de pelo menos três controladores virtuais.
4. API e banco de dados.
5. Dashboard web com estados e conectividade.
6. Configuração de temporizações dentro de limites.
7. Heartbeat, timeout e histórico.
8. Testes automatizados essenciais.

## Arquitetura resumida

```mermaid
flowchart TB
  U[Operador] --> WEB[React Web]
  WEB <--> API[Backend REST]
  WEB <--> WS[WebSocket]
  API --> APP[Serviços de aplicação]
  APP <--> DB[(PostgreSQL)]
  APP <--> DM[Device Manager]
  DM --> USB[Adaptador USB Serial]
  DM --> SIM[Adaptadores virtuais]
  USB --> ESP[ESP32 físico]
  SIM --> V1[CRZ-002]
  SIM --> V2[CRZ-003]
  SIM --> V3[CRZ-004]
  ESP -. evolução .-> RS[Gateway RS-485]
```

A rede RS-485 futura será um barramento multidrop endereçado, com gateway responsável pelo controle de acesso ao meio. A topologia física em linha não implica retransmissão obrigatória de mensagens por cada ESP32.

## Estrutura do repositório

```text
sema-link/
├── apps/
│   ├── web/
│   └── api/
├── firmware/
│   └── esp32/
├── packages/
│   ├── contracts/
│   └── protocol/
├── simulator/
├── database/
├── docs/
│   ├── product/
│   ├── requirements/
│   ├── architecture/
│   ├── communication/
│   ├── firmware/
│   ├── api/
│   ├── testing/
│   └── adr/
├── tests/
│   ├── integration/
│   └── e2e/
├── scripts/
│   └── github/
└── .github/
```

## Documentação

- [Visão do produto](docs/product/vision.md)
- [Escopo](docs/product/scope.md)
- [Requisitos do sistema](docs/requirements/system-requirements.md)
- [Arquitetura técnica](docs/architecture/technical-architecture.md)
- [Protocolo SLP](docs/communication/slp-protocol.md)
- [Decisões arquiteturais](docs/adr/README.md)
- [Guia de desenvolvimento](docs/development.md)
- [Segurança](docs/security.md)
- [Testes](docs/testing/strategy.md)
- [Backlog GitHub Projects](docs/project-management/github-projects.md)

## Começando

As instruções detalhadas serão adicionadas junto à implementação de cada aplicação. Pré-requisitos previstos:

- Git
- Node.js LTS
- npm
- Docker e Docker Compose
- PlatformIO
- VS Code
- ESP32 e cabo USB

## Fluxo de contribuição

1. Atualize sua branch `develop`.
2. Crie uma branch `feature/*`, `fix/*` ou `docs/*`.
3. Faça commits seguindo Conventional Commits.
4. Execute os testes aplicáveis.
5. Abra um Pull Request para `develop`.
6. Relacione o PR à Issue correspondente.

## Conventional Commits

Exemplos:

```text
feat(firmware): implement traffic state machine
feat(api): add controller registration endpoint
fix(protocol): reject invalid frame length
docs(architecture): document device communication
test(simulator): cover heartbeat timeout
chore(ci): add backend validation workflow
```

## Segurança e limitações

- A autonomia local é obrigatória no desenho do sistema.
- CRC detecta erros acidentais; não autentica remetentes.
- Comandos remotos devem ser validados no backend e no firmware.
- A perda de comunicação não deve interromper o ciclo local demonstrativo.
- O protótipo não controla equipamentos viários reais.

Consulte [SECURITY.md](SECURITY.md) para reportar vulnerabilidades.

## Status

Projeto em fase de concepção e estruturação do repositório.
