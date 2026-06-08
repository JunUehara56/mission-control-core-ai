# Mission Control Core AI
## Informações da Missão
- Nome da missão: Mission Control Core AI
- Nome da equipe: Equipe Cloud

## Integrantes
- Jun Uehara – RM: 570537
- Felipe de Souza Gallo – RM: 569680

## Proposta do Projeto
O projeto Mission Control Core AI simula um sistema inteligente de monitoramento orbital.

A proposta é acompanhar o funcionamento de um satélite experimental durante diferentes ciclos da missão, analisando automaticamente dados operacionais e identificando possíveis falhas nos sistemas.

## Objetivo do Projeto
O objetivo do projeto é desenvolver um sistema capaz de:
- armazenar dados simulados de uma missão espacial;
- analisar ciclos de monitoramento orbital;
- gerar alertas automáticos;
- calcular o nível de risco de cada ciclo;
- identificar a tendência da missão;
- apontar qual área foi mais afetada;
- gerar um relatório final automático no terminal.

## Estrutura do Código
A missão é simulada por meio de ciclos de monitoramento.

Cada ciclo representa um momento da missão.

```
Ciclo 1 — Inicialização do satélite orbital
Ciclo 2 — Sincronização da transmissão de dados
Ciclo 3 — Interferência nos sensores orbitais
Ciclo 4 — Instabilidade crítica dos sensores orbitais
Ciclo 5 — Falha crítica de comunicação
Ciclo 6 — Recuperação parcial dos sistemas
```
Em cada ciclo, o sistema analisará os dados da missão e responder automaticamente:
```
A missão está estável, em alerta ou crítica?
Qual informação das áreas monitoradas possui maior risco?
O status geral está melhorando ou piorando?
Qual ação recomendada deve ser apresentada?
```

## O que é a matriz dados_missao?
A matriz dados_missao é uma lista de listas utilizada para armazenar os ciclos de monitoramento da missão.

Cada linha representa um ciclo da missão.

Cada coluna representa uma informação monitorada.

A estrutura da matriz segue o seguinte modelo, contendo 6 ciclos de monitoramento:
```
dados_missao = [
    [temperatura, comunicacao, energia, sensores, estabilidade],
    [temperatura, comunicacao, energia, sensores, estabilidade],
    [temperatura, comunicacao, energia, sensores, estabilidade],
    [temperatura, comunicacao, energia, sensores, estabilidade],
    [temperatura, comunicacao, energia, sensores, estabilidade],
    [temperatura, comunicacao, energia, sensores, estabilidade]
]
```

## Significado de Cada Coluna
```
[temperatura, comunicacao, energia, sensores, estabilidade]
```
| Posição | Informação | Exemplo | Significado |
|---------|------------|---------|-------------|
| 0       | Temperatura     | 22      |Temperatura interna do satélite, em °C             |
| 1       | Comunicação   | 90      |Qualidade do sinal de comunicação com a Terra, em %             |
| 2       | Energia     | 97      |Carga do satélite, em %             |
| 3       | Sensores    | 82      |Funcionamento dos sensores orbitais, em %             |
| 4       | Estabilidade    | 98      |Estabilidade dos sistemas, em %             |

## Matriz com Dados Simulados
A Equipe Cloud utilizou os seguintes dados simulados:
```
dados_missao = [
    [22, 90, 97, 82, 98],
    [26, 88, 83, 85, 89],
    [40, 38, 54, 70, 83],
    [34, 66, 38, 49, 76],
    [27, 29, 33, 49, 71],
    [21, 86, 36, 53, 72]
]
```

## Interpretação de uma Linha da Matriz
A linha abaixo:
```
[22, 90, 97, 82, 98]
```
representa um ciclo da missão com os seguintes dados:
```
Temperatura: 22 °C
Comunicação: 90%
Energia: 97%
Sensores: 82%
Estabilidade: 98%
```
## Áreas Monitoradas da Missão
O sistema tem uma lista com as áreas monitoradas, relacionada às colunas da matriz dados_missao.

Ele também usa essas áreas para exibir o relatório final e identificar qual delas acumulou maior risco durante a missão.
```
areas_monitoradas = [
    "Controle térmico",
    "Comunicação orbital",
    "Sistema de energia",
    "Sensores orbitais",
    "Estabilidade operacional"
]

temperatura → Controle térmico
comunicação → Comunicação orbital
energia → Sistema de energia
sensores → Sensores orbitais
estabilidade → Estabilidade operacional
```
## Regras de Alerta
O sistema classifica cada informação analisada como:
```
ESTÁVEL 
ALERTA
CRÍTICO
```

### Temperatura
| Temperatura | Classificação |
|-------------|---------------|
| Menor que 15°C | ALERTA |
| 15°C até 30°C | ESTÁVEL |
| 31°C até 38°C | ALERTA |
| Acima de 38°C | CRÍTICO |

### Comunicação
| Comunicação| Classificação |
|-------------|---------------|
| Menor que 35% | CRÍTICO |
| de 35% até 69% | ALERTA |
| de 70% ou mais | ESTÁVEL|

### Energia
| Energia        | Classificação |
|----------------|---------------|
| Menor que 30%  | CRÍTICO |
| de 30% até 59% | ALERTA |
| de 60% ou mais | ESTÁVEL|

### Sensores
| Sensores       | Classificação |
|----------------|---------------|
| Menor que 50%  | CRÍTICO |
| de 50% até 74% | ALERTA |
| de 75% ou mais | ESTÁVEL|

### Estabilidade
| Estabilidade   | Classificação |
|----------------|---------------|
| Menor que 60%  | CRÍTICO |
| de 60% até 79% | ALERTA |
| de 80% ou mais | ESTÁVEL|

## Pontuação de Risco
Cada classificação deve gerar uma pontuação.
```
ESTÁVEL = 0 pontos
ALERTA = 1 ponto
CRÍTICO = 2 pontos
```
Como cada ciclo possui 5 informações monitoradas, a pontuação máxima de um ciclo será de 10 pontos.

Exemplo:
```
Temperatura: CRÍTICO = 2 pontos
Comunicação: ALERTA = 1 ponto
Energia: CRÍTICO = 2 pontos
Sensores: ESTÁVEL = 0 ponto
Estabilidade: ALERTA = 1 ponto

Total do ciclo: 6 pontos
```

## Classificação do Ciclo
Após calcular a pontuação total, o sistema classifica cada ciclo.

| Pontuação      | Classificação |
|----------------|---------------|
| 0 a 2 pontos  | OPERAÇÃO ESTÁVEL |
| 3 a 5 pontos | ALERTA OPERACIONAL |
| 6 a 10 pontos | FALHA CRÍTICA|


## Análise da Tendência da Missão
O sistema compara o risco do primeiro ciclo com o risco do último ciclo.

A partir dessa comparação, o programa informa se a missão:
- melhorou;
- piorou;
- permaneceu estável.

```
Se o risco do último ciclo for maior que o risco do primeiro ciclo:
Os sistemas apresentaram retrocesso operacional.

Se o risco do último ciclo for menor que o risco do primeiro ciclo:
Os sistemas apresentaram progressão operacional.

Se o risco do último ciclo for igual ao risco do primeiro ciclo:
Os sistemas permaneceram estáveis em relação ao início da operação.
```

## Identificação da Área Mais Afetada
O sistema soma a pontuação de risco de cada área ao longo de todos os ciclos.
Exemplo:
```
Controle térmico: 4 pontos
Comunicação orbital: 5 pontos
Sistema de energia: 6 pontos
Sensores orbitais: 3 pontos
Estabilidade operacional: 4 pontos
```

Nesse caso, a área mais afetada seria:
```
Sistema de energia
```
Essa informação aparecerá no relatório final.

## Recomendações Automáticas
O sistema gera recomendações automáticas durante os ciclos da missão.
```
Temperatura crítica: Ativar estabilização térmica do satélite.
Comunicação crítica: Restabelecer comunicação com a base terrestre.
Energia crítica: Reduzir consumo energético dos sistemas secundários.
Sensores críticos: Recalibrar sensores orbitais.
Estabilidade crítica: Estabilizar operação orbital do satélite.
```

## Relatório Final
O relatório final documenta os principais dados da missão, como a tendência operacional, a pontuação acumulada pelas áreas monitoradas, o sistema mais comprometido durante a operação e a classificação final da missão.
```
============================================================
RELATÓRIO FINAL
============================================================
Missão: Mission Control Core AI
Equipe: Equipe Cloud

Tendência da missão:
Os sistemas apresentaram retrocesso operacional.

Pontuação acumulada por área:
Controle térmico: 3 pontos
Comunicação orbital: 4 pontos
Sistema de energia: 4 pontos
Sensores orbitais: 6 pontos
Estabilidade operacional: 3 pontos

Sistema mais comprometido durante a operação:
Sensores orbitais

Classificação final da missão:
ALERTA OPERACIONAL
```