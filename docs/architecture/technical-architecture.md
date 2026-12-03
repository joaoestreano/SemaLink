# Arquitetura Técnica — SemaLink

**ID:** SEMALINK-DAT-001  
**Versão:** 1.0.0

## 1. Estilo arquitetural

Arquitetura distribuída, modular e híbrida. A plataforma supervisiona e configura; cada controlador executa localmente sua máquina de estados.

## 2. Visão de componentes

```mermaid
flowchart TB
  USER[Operador] --> WEB[React + TypeScript]
  WEB <--> API[REST API]
  WEB <--> WS[WebSocket]
  API --> APP[Application Services]
  APP <--> DB[(PostgreSQL)]
  APP <--> DM[Device Manager]
  DM --> SERIAL[USB Serial Adapter]
  DM --> SIM[Virtual Device Adapter]
  SERIAL --> ESP[ESP32 físico]
  SIM --> V[Controladores virtuais]
  ESP -. evolução .-> RS[Gateway RS-485]
```

## 3. Stack

| Camada | Tecnologia |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Node.js, Express, TypeScript |
| Banco | PostgreSQL |
| ORM | Prisma |
| Tempo real | WebSocket |
| Firmware | C++, PlatformIO, Arduino framework |
| Comunicação inicial | USB Serial |
| Comunicação futura | RS-485 |
| Testes | Vitest, Supertest e testes de firmware |
| API docs | OpenAPI / Swagger |

## 4. Backend

Camadas:
- Routes: definição dos endpoints.
- Controllers: entrada e saída HTTP.
- Services: regras de negócio.
- Repositories: persistência.
- Communication: adaptadores e protocolo.
- Shared: tipos, erros e utilitários.

## 5. Firmware

Módulos:
- Application: inicialização e coordenação.
- TrafficController: máquina de estados.
- Hardware: GPIO e LEDs.
- Communication: quadros e serialização.
- Safety: watchdog, validações e falhas.

A máquina de estados deverá usar temporização não bloqueante, por exemplo com `millis()`, sem delays longos no loop principal.

Estados demonstrativos: INITIALIZING, ALL_RED, NS_GREEN, NS_YELLOW, EW_GREEN, EW_YELLOW, MAINTENANCE e FAULT. Transições e intertravamentos devem ser validados localmente.

## 6. Comunicação

### Protótipo
Backend ↔ USB Serial ↔ ESP32.

### Evolução
Backend ↔ Gateway ↔ barramento RS-485 multidrop ↔ controladores.

RS-485 define a camada elétrica. O SLP definirá enquadramento, endereçamento, tipos de mensagem, sequência, tamanho e CRC. O gateway controla o acesso ao barramento. Não há retransmissão obrigatória entre controladores.

## 7. Simulador

Adaptadores comuns:
- SerialDeviceAdapter.
- VirtualDeviceAdapter.

Cada dispositivo virtual deve oferecer identidade, estado, máquina de estados, heartbeat, configurações e injeção de falhas.

## 8. Persistência

Entidades iniciais:
- User
- Intersection
- Controller
- TrafficConfiguration
- Command
- DeviceEvent
- AuditLog

Relacionamentos e restrições serão detalhados no schema Prisma.

## 9. Segurança

- Hash seguro de senhas.
- RBAC.
- Validação no backend e firmware.
- Auditoria.
- Proteção contra repetição de comandos.
- Limites de tamanho e CRC nos quadros.
- CRC não substitui autenticação criptográfica.

## 10. Limites

Projeto experimental em bancada. Não destinado a vias públicas, equipamentos de potência ou sistemas certificados de sinalização.
