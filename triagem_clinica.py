# parte 1
def calcular_imc(peso_kg: float, altura_m: float) -> float:
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0
    else:
        imc = peso_kg / (altura_m * altura_m)
        imc_arredondado = round(imc, 1)
        return imc_arredondado


# parte 2
def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple[str, str]:
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc >= 18.5 and imc <= 24.9:
        classificacao = "Peso normal ✅"
    elif imc >= 25.0 and imc <= 29.9:
        classificacao = "Sobrepeso ⚠️"
    else:
        classificacao = "Obesidade ❌"

    if verificar_risco == True and imc >= 30.0:
        alerta = "Risco cardiovascular elevado 🚨"
    else:
        alerta = ""

    return classificacao, alerta


# parte 3
def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    imc_paciente = calcular_imc(peso, altura)
    classif, alerta = classificar_imc(imc_paciente)

    print("====================================")
    print("   🏥 CLÍNICA VIDA+ — TRIAGEM")
    print("====================================")
    print(f"Paciente : {nome}")
    print(f"Idade    : {idade} anos")
    print(f"Peso/Alt : {peso} kg / {altura} m")
    print("------------------------------------")
    print(f"IMC          : {imc_paciente}")

    if alerta != "":
        print(f"Classificação: {classif} {alerta}")
    else:
        print(f"Classificação: {classif}")

    print("====================================")


# parte 4
def calcular_imc_medio(lista_imcs: list[float]) -> float:
    quantidade = len(lista_imcs)
    if quantidade == 0:
        return 0.0
    else:
        soma = 0.0
        for valor in lista_imcs:
            soma = soma + valor
        media = soma / quantidade
        return round(media, 1)


def contar_classificacoes(lista_imcs: list[float]) -> tuple[int, int, int, int]:
    abaixo = 0
    normal = 0
    sobrepeso = 0
    obesidade = 0

    for imc in lista_imcs:
        if imc < 18.5:
            abaixo = abaixo + 1
        elif imc >= 18.5 and imc <= 24.9:
            normal = normal + 1
        elif imc >= 25.0 and imc <= 29.9:
            sobrepeso = sobrepeso + 1
        else:
            obesidade = obesidade + 1

    return abaixo, normal, sobrepeso, obesidade


def relatorio_diario_clinica(nome_unidade: str, lista_imcs: list[float]) -> None:
    print("╔══════════════════════════════════╗")
    print(f"║  📊 RELATÓRIO — TURNO: {nome_unidade.upper():<10}║")
    print("╠══════════════════════════════════╣")

    total_pacientes = len(lista_imcs)

    if total_pacientes == 0:
        print("  Nenhum paciente triado ainda.")
    else:
        imc_medio = calcular_imc_medio(lista_imcs)
        abaixo, normal, sobrepeso, obesidade = contar_classificacoes(lista_imcs)

        print(f"  Pacientes triados : {total_pacientes}")
        print(f"  IMC médio         : {imc_medio}")
        print("  ────────────────────────────────")
        print(f"  Abaixo do peso    : {abaixo}")
        print(f"  Peso normal       : {normal}")
        print(f"  Sobrepeso         : {sobrepeso}")
        print(f"  Obesidade         : {obesidade}")

    print("╚══════════════════════════════════╝")


# parte 5
def verificar_pressao(sistolica: int, diastolica: int) -> str:
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva 🚨"
    elif sistolica >= 140 or diastolica >= 90:
        return "Hipertensão ⚠️"
    elif sistolica >= 130 or diastolica >= 80:
        return "Pressão Elevada"
    else:
        return "Normal ✅"


def definir_prioridade(classif_imc: str, classif_pressao: str) -> str:
    if classif_pressao == "Crise Hipertensiva 🚨":
        return "URGENTE 🚨"
    elif classif_imc == "Obesidade ❌" or classif_pressao == "Hipertensão ⚠️":
        return "Prioritário ⚠️"
    else:
        return "Normal"


def emitir_ficha_completa(
    nome: str,
    idade: int,
    peso: float,
    altura: float,
    sistolica: int,
    diastolica: int
) -> None:
    imc = calcular_imc(peso, altura)
    classif_imc, alerta_imc = classificar_imc(imc)
    classif_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classif_imc, classif_pressao)

    print("====================================")
    print("   🏥 CLÍNICA VIDA+ — FICHA COMPLETA")
    print("====================================")
    print(f"Paciente   : {nome}")
    print(f"Idade      : {idade} anos")
    print(f"IMC        : {imc} — {classif_imc}")

    if alerta_imc != "":
        print(f"Alerta IMC : {alerta_imc}")

    print(f"Pressão    : {sistolica}/{diastolica} mmHg — {classif_pressao}")
    print("------------------------------------")
    print(f"PRIORIDADE : {prioridade}")
    print("====================================")


# __________________________________________________________________________________________________

# ==========================================
# TESTES DOS EXERCÍCIOS 
# ==========================================

print("--- TESTE 01 ---")
imc = calcular_imc(70, 1.75)
print(f"IMC: {imc}")
imc2 = calcular_imc(95, 1.70)
print(f"IMC: {imc2}")
invalido = calcular_imc(-5, 1.70)
print(f"IMC: {invalido}")

print("\n--- TESTE 02 ---")
classif, alerta = classificar_imc(22.9)
print(f"{classif} {alerta}")
classif2, alerta2 = classificar_imc(32.9)
print(f"{classif2} {alerta2}")
classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
print(f"{classif3} {alerta3}")

print("\n--- TESTE 03 ---")
emitir_ficha("Maria Souza", 34, 70, 1.75)
print()
emitir_ficha("João Pedro", 45, 95, 1.70)

print("\n--- TESTE 04 ---")
imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]
relatorio_diario_clinica("Manhã", imcs_manha)
print()
relatorio_diario_clinica("Tarde", [])

print("\n--- TESTE 05 ---")
emitir_ficha_completa(
    nome="Carlos Andrade",
    idade=58,
    peso=95,
    altura=1.70,
    sistolica=185,
    diastolica=110
)
print()
emitir_ficha_completa(
    nome="Beatriz Lima",
    idade=29,
    peso=60,
    altura=1.65,
    sistolica=118,
    diastolica=76
)
