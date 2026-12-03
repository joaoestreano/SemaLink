# Documento de Requisitos do Sistema

**ID:** SEMALINK-DRS-001  
**Versão:** 1.0.0  
**Status:** Baseline inicial

## 1. Objetivo

Especificar requisitos funcionais, não funcionais, regras e critérios de aceitação do SemaLink, um protótipo experimental de gerenciamento distribuído de semáforos.

## 2. Atores

- Administrador: gerencia usuários, dispositivos e infraestrutura.
- Operador: monitora cruzamentos e solicita configurações.
- Controlador físico: executa ciclo local e comunica estado.
- Controlador virtual: simula o contrato lógico de um dispositivo.
- Backend: aplica regras, persiste dados e coordena comunicação.
- Gateway: intermedeia plataforma e rede física futura.

## 3. Requisitos funcionais

| ID | Requisito |
|---|---|
| RF-001 | Autenticar usuários. |
| RF-002 | Gerenciar usuários e permissões. |
| RF-003 | Cadastrar e editar cruzamentos. |
| RF-004 | Cadastrar controladores com identificador e endereço únicos. |
| RF-005 | Monitorar estado e conectividade dos controladores. |
| RF-006 | Representar visualmente os estados dos sinais. |
| RF-007 | Configurar temporizações dentro de limites locais. |
| RF-008 | Executar a máquina de estados localmente. |
| RF-009 | Suportar comunicação RS-485 multidrop na evolução física. |
| RF-010 | Comunicar com o ESP32 inicial por USB Serial. |
| RF-011 | Simular múltiplos controladores virtuais. |
| RF-012 | Implementar heartbeat periódico. |
| RF-013 | Detectar timeout e indisponibilidade. |
| RF-014 | Registrar eventos operacionais. |
| RF-015 | Registrar comandos e seus resultados. |
| RF-016 | Sincronizar configurações validadas. |
| RF-017 | Disponibilizar estado de manutenção. |
| RF-018 | Simular perda, atraso e duplicidade de mensagens. |
| RF-019 | Exibir cruzamentos em mapa demonstrativo. |
| RF-020 | Auditar ações administrativas. |

## 4. Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF-001 | O ciclo local não depende da conexão com o backend. |
| RNF-002 | API protegida por autenticação e autorização. |
| RNF-003 | Entradas e comandos são validados. |
| RNF-004 | Estados conflitantes são impedidos pela lógica local. |
| RNF-005 | Novos dispositivos podem ser adicionados sem reestruturar a plataforma. |
| RNF-006 | Código modular e testável. |
| RNF-007 | Logs estruturados e indicadores de conectividade. |
| RNF-008 | Interface atualizada sem recarga completa. |
| RNF-009 | Compatibilidade com navegadores modernos. |
| RNF-010 | Testes automatizados para módulos críticos. |
| RNF-011 | Estados seguros definidos para inicialização e falhas. |
| RNF-012 | Documentação de API, protocolo e instalação. |

## 5. Regras de negócio

- RN-001: cada controlador possui ID e endereço únicos.
- RN-002: cada controlador pertence a um cruzamento.
- RN-003: a execução das fases é local.
- RN-004: comandos remotos não podem ignorar validações locais.
- RN-005: configuração só é aplicada após confirmação do dispositivo.
- RN-006: perda de comunicação não interrompe o ciclo local.
- RN-007: movimentos incompatíveis nunca recebem liberação simultânea.
- RN-008: quadros são endereçados.
- RN-009: comandos duplicados não são aplicados novamente.
- RN-010: simuladores implementam o mesmo contrato lógico dos dispositivos físicos.

## 6. Critérios de aceitação do MVP

1. ESP32 executa ciclo demonstrativo.
2. Plataforma exibe estado do ESP32.
3. Pelo menos três dispositivos virtuais são monitorados.
4. Temporizações permitidas podem ser atualizadas.
5. Indisponibilidade é detectada.
6. Ciclo local continua sem backend.
7. Eventos e comandos são persistidos.
8. Simulador reproduz falhas.
9. Frontend e backend estão integrados.
10. Testes essenciais passam.

## 7. Restrições

- Um ESP32 disponível.
- Sem transceptor RS-485 inicialmente.
- LEDs de baixa tensão.
- Simulação necessária para expansão.
- Sem homologação para uso viário.
