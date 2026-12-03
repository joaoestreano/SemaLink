# Estratégia de Testes

## Firmware
- Inicialização e estado inicial.
- Transições válidas e inválidas.
- Temporização não bloqueante.
- Validação de parâmetros.
- Comandos malformados.
- Perda de comunicação.

## Backend
- Services e regras de negócio.
- Repositories.
- Endpoints e autorização.
- Idempotência e duplicidade.
- Timeout e reconexão.
- Adaptadores serial e virtual.

## Frontend
- Componentes.
- Formulários e validação.
- Permissões.
- Atualizações WebSocket.
- Estados online/offline.

## Integração
- Backend com ESP32 físico.
- Backend com simuladores.
- API com banco.
- Frontend com API e WebSocket.
- Falhas de comunicação simuladas.

## Critério
Testes devem ser repetíveis, independentes quando possível e executados na CI para os módulos compatíveis.
