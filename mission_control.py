nome_missao = "Mission Control Core AI"
nome_equipe = "Equipe Cloud"

# MATRIZ PRINCIPAL DA MISSÃO
# [temperatura, comunicacao, energia, sensores, estabilidade]
dados_missao = [
    [22, 90, 97, 82, 98],
    [26, 88, 83, 85, 89],
    [40, 38, 54, 70, 83],
    [34, 66, 38, 49, 76],
    [27, 29, 33, 49, 71],
    [21, 86, 36, 53, 72]
]

# ÁREAS MONITORADAS
areas_monitoradas = [
    "Controle térmico",
    "Comunicação orbital",
    "Sistema de energia",
    "Sensores orbitais",
    "Estabilidade operacional"
]

# FUNÇÕES DE ANÁLISE
def analisar_temperatura(valor):
    if valor < 15:
        return "ALERTA", 1
    elif valor <= 30:
        return "ESTÁVEL", 0
    elif valor <= 38:
        return "ALERTA", 1
    else:
        return "CRÍTICO", 2

def analisar_comunicacao(valor):
    if valor < 35:
        return "CRÍTICO", 2
    elif valor <= 69:
        return "ALERTA", 1
    else:
        return "ESTÁVEL", 0

def analisar_energia(valor):
    if valor < 30:
        return "CRÍTICO", 2
    elif valor <= 59:
        return "ALERTA", 1
    else:
        return "ESTÁVEL", 0

def analisar_sensores(valor):
    if valor < 50:
        return "CRÍTICO", 2
    elif valor <= 74:
        return "ALERTA", 1
    else:
        return "ESTÁVEL", 0

def analisar_estabilidade(valor):
    if valor < 60:
        return "CRÍTICO", 2
    elif valor <= 79:
        return "ALERTA", 1
    else:
        return "ESTÁVEL", 0

# CLASSIFICAÇÃO DO CICLO
def classificar_ciclo(pontos):
    if pontos <= 2:
        return "OPERAÇÃO ESTÁVEL"
    elif pontos <= 5:
        return "ALERTA OPERACIONAL"
    else:
        return "FALHA CRÍTICA"

# RECOMENDAÇÕES AUTOMÁTICAS
def gerar_recomendacao(alertas):
    recomendacoes = []
    if "temperatura" in alertas:
        recomendacoes.append(
            "Ativar estabilização térmica do satélite."
        )
    if "comunicacao" in alertas:
        recomendacoes.append(
            "Restabelecer comunicação com a base terrestre."
        )
    if "energia" in alertas:
        recomendacoes.append(
            "Reduzir consumo energético dos sistemas secundários."
        )
    if "sensores" in alertas:
        recomendacoes.append(
            "Recalibrar sensores orbitais."
        )
    if "estabilidade" in alertas:
        recomendacoes.append(
            "Estabilizar operação orbital do satélite."
        )

    if len(recomendacoes) == 0:
        return "Nenhuma ação necessária."
    return " | ".join(recomendacoes)

# RELATÓRIO DA MISSÃO
print("============================================================")
print("                   MISSION CONTROL CORE AI                  ")
print("============================================================")
print(f"Missão: {nome_missao}")
print(f"Equipe: {nome_equipe}")
print("============================================================")

# Lista para guardar os riscos dos ciclos
riscos_ciclos = []
# Lista para somar pontuação das áreas
pontuacao_areas = [0, 0, 0, 0, 0]

# ANÁLISE DOS CICLOS
for i in range(len(dados_missao)):
    print(f"\nCICLO {i + 1}")
    print("--------------------------------------------------------")
    temperatura = dados_missao[i][0]
    comunicacao = dados_missao[i][1]
    energia = dados_missao[i][2]
    sensores = dados_missao[i][3]
    estabilidade = dados_missao[i][4]

    # Análises
    status_temp, risco_temp = analisar_temperatura(temperatura)
    status_com, risco_com = analisar_comunicacao(comunicacao)
    status_ene, risco_ene = analisar_energia(energia)
    status_sen, risco_sen = analisar_sensores(sensores)
    status_est, risco_est = analisar_estabilidade(estabilidade)

    # Soma total do ciclo
    pontuacao_total = (
        risco_temp +
        risco_com +
        risco_ene +
        risco_sen +
        risco_est
    )
    riscos_ciclos.append(pontuacao_total)

    # Soma pontuação por área
    pontuacao_areas[0] += risco_temp
    pontuacao_areas[1] += risco_com
    pontuacao_areas[2] += risco_ene
    pontuacao_areas[3] += risco_sen
    pontuacao_areas[4] += risco_est

    # Classificação do ciclo
    classificacao = classificar_ciclo(pontuacao_total)
    alertas = []
    if risco_temp == 2:
        alertas.append("temperatura")
    if risco_com == 2:
        alertas.append("comunicacao")
    if risco_ene == 2:
        alertas.append("energia")
    if risco_sen == 2:
        alertas.append("sensores")
    if risco_est == 2:
        alertas.append("estabilidade")
    recomendacao = gerar_recomendacao(alertas)

    # EXIBIÇÃO DOS DADOS
    print(f"Temperatura: {temperatura}°C | {status_temp}")
    print(f"Comunicação: {comunicacao}% | {status_com}")
    print(f"Energia: {energia}% | {status_ene}")
    print(f"Sensores: {sensores}% | {status_sen}")
    print(f"Estabilidade: {estabilidade}% | {status_est}")

    print(f"\nPontuação total: {pontuacao_total}")
    print(f"Status operacional: {classificacao}")
    print(f"Ação recomendada: {recomendacao}")

# RELATÓRIO FINAL
print("\n============================================================")
print("RELATÓRIO FINAL")
print("============================================================")
print(f"Missão: {nome_missao}")
print(f"Equipe: {nome_equipe}")

# TENDÊNCIA DA MISSÃO
print("\nTendência da missão:")
if riscos_ciclos[-1] > riscos_ciclos[0]:
    print("Os sistemas apresentaram retrocesso operacional.")
elif riscos_ciclos[-1] < riscos_ciclos[0]:
    print("Os sistemas apresentaram progressão operacional.")
else:
    print(
        "Os sistemas permaneceram estáveis "
        "em relação ao início da operação."
    )

# ÁREA MAIS AFETADA
print("\nPontuação acumulada por área:")
for i in range(len(areas_monitoradas)):
    print(
        f"{areas_monitoradas[i]}: "
        f"{pontuacao_areas[i]} pontos"
    )

maior_risco = max(pontuacao_areas)
indice_maior = pontuacao_areas.index(maior_risco)
print("\nSistema mais comprometido durante a operação:")
print(areas_monitoradas[indice_maior])

# STATUS FINAL
pontuacao_final = riscos_ciclos[-1]
status_final = classificar_ciclo(pontuacao_final)
print("\nClassificação final da missão:")
print(status_final)