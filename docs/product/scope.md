# Escopo — SemaLink

## Incluído no MVP

- Um ESP32 físico ligado por USB Serial.
- Múltiplos controladores virtuais.
- Máquina de estados demonstrativa.
- API REST e WebSocket.
- Cadastro de cruzamentos e controladores.
- Monitoramento de estado e heartbeat.
- Configuração validada de temporizações.
- Registro de comandos e eventos.
- Simulação de perda de comunicação.
- Dashboard web.

## Fora do MVP

- Operação em vias públicas.
- Integração com controladores certificados.
- Acionamento de cargas ou semáforos de potência.
- Sensores físicos de tráfego.
- Otimização adaptativa de trânsito.
- Inteligência artificial.
- Alta disponibilidade física.

## Premissas

- Existe apenas um ESP32 disponível inicialmente.
- A rede RS-485 será implementada em etapa posterior, após aquisição de transceptores.
- O backend poderá operar com dispositivos virtuais e físicos por adaptadores.
- Os LEDs serão de baixa tensão e utilizados em bancada.

## Critério de conclusão do MVP

O MVP deve demonstrar o ESP32 físico e pelo menos três controladores virtuais na mesma plataforma, com monitoramento, configuração permitida, falhas simuladas, persistência e testes essenciais.
