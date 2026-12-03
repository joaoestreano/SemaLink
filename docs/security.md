# Segurança

## Escopo

Este documento orienta a segurança do protótipo experimental. Não constitui certificação ou análise de segurança funcional para infraestrutura viária.

## Controles

- Hash de senhas com algoritmo apropriado.
- Autorização baseada em papéis.
- Validação de entrada.
- Rate limiting na autenticação e endpoints sensíveis.
- Segredos em variáveis de ambiente.
- Logs sem credenciais ou tokens.
- Auditoria de ações administrativas.
- Proteção contra repetição de comandos.
- CRC para detectar erros acidentais de transmissão.
- Autenticação criptográfica como requisito a avaliar antes de qualquer exposição da rede.

## Segurança operacional

O ciclo demonstrativo deve continuar localmente durante perda de conexão. Estados e transições precisam ser validados pelo firmware. O protótipo deve usar LEDs de baixa tensão em bancada e nunca ser conectado a equipamentos de via pública.
