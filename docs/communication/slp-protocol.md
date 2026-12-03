# SLP — SemaLink Protocol

**Status:** Especificação pendente de detalhamento e aprovação.

## Objetivo

Definir um protocolo versionado para troca de mensagens entre gateway e controladores SemaLink, inicialmente sobre USB Serial e futuramente sobre RS-485.

## Campos previstos

| Campo | Descrição |
|---|---|
| SOF | Delimitador de início |
| VERSION | Versão do protocolo |
| SOURCE | Endereço de origem |
| DESTINATION | Endereço de destino |
| SEQUENCE | Identificador sequencial |
| MESSAGE_TYPE | Tipo de mensagem |
| LENGTH | Tamanho do payload |
| PAYLOAD | Conteúdo |
| CRC | Verificação de integridade |

## Mensagens previstas

- HELLO
- HEARTBEAT
- STATUS_REQUEST
- STATUS_RESPONSE
- CONFIG_UPDATE
- CONFIG_ACK
- COMMAND_RESULT
- ERROR

## Requisitos do protocolo

- Enquadramento inequívoco.
- Comprimento máximo definido.
- Validação de versão e endereço.
- CRC definido formalmente.
- Timeout e política de retry.
- Detecção de duplicidade.
- ACK de recebimento separado de resultado de aplicação.
- Compatibilidade futura entre versões.
- Controle de acesso ao barramento pelo gateway.

## Decisões ainda necessárias

1. Baud rate e parâmetros seriais.
2. Codificação binária e endianness.
3. Delimitação e escaping ou framing por comprimento.
4. Polinômio, inicialização e cobertura do CRC.
5. Tamanho máximo do quadro.
6. Endereços reservados e broadcast.
7. Política de retry e backoff.
8. Temporização de turnaround RS-485.
9. Autenticação ou proteção criptográfica em evolução futura.

Nenhum valor elétrico ou parâmetro de transmissão deve ser tratado como definitivo até validação com os transceptores escolhidos.
