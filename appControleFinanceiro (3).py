#Importação de bibliotecas
from datetime import datetime
from decimal import Decimal, InvalidOperation

# ------------------------------
# FUNÇÃO AUXILIAR REUTILIZÁVEL
# ------------------------------
def ordenar_por_data(lista_movimentos):
    lista_ordenada = lista_movimentos.copy()
    
    # Ordenar a lista pela data
    for i in range(len(lista_ordenada)):
        for j in range(i + 1, len(lista_ordenada)):
            data_i = datetime.strptime(lista_ordenada[i]['data'], "%d/%m/%Y")
            data_j = datetime.strptime(lista_ordenada[j]['data'], "%d/%m/%Y")
            if data_i > data_j:
                temp = lista_ordenada[i]
                lista_ordenada[i] = lista_ordenada[j]
                lista_ordenada[j] = temp
    
    return lista_ordenada

# ------------------------------
# Funções auxiliares
# ------------------------------
def pegar_data():
    dataInput = input("Data entrada/saída (DD/MM/AAAA) [Pressione Enter para considerar a data de hoje]: ").strip()
    if dataInput == "":
        return datetime.today().strftime("%d/%m/%Y")

    try:
        data_obj = datetime.strptime(dataInput, "%d/%m/%Y")
        return data_obj.strftime("%d/%m/%Y")
    except:
        print("Data inválida, tente novamente.")
        return pegar_data()

def pegar_valor():
    valorInput = input("Valor (ex: 1200.50 ou 1200,50): ").strip()
    valorInput = valorInput.replace(",", ".")
    try:
        return Decimal(valorInput)
    except InvalidOperation:
        print("Valor inválida, tente novamente.")
        return pegar_valor()

# ------------------------------
# Registrar entrada ou saída
# ------------------------------
def registrar(movimentos, codigoRegistro, tipo):
    print(f"\n--- Nova {tipo.upper()} ---")
    data = pegar_data()
    valor = pegar_valor()
    categoria = input("Categoria: ")
    descricao = input("Descrição: ")

    movimentos.append({
        'codigoRegistro': codigoRegistro,
        'data': data,
        'tipo': tipo,
        'valor': valor,
        'categoria': categoria,
        'descricao': descricao
    })
    
    codigoRegistro += 1
    print("Registro salvo!\n")
    
    return movimentos, codigoRegistro

# ------------------------------
# Listar lançamentos
# ------------------------------
def listar(movimentos):
    if not movimentos:
        print("\nNenhum registro encontrado.\n")
        return

    movimentos_ordenados = ordenar_por_data(movimentos)

    print("\nCÓDIGO REGISTRO | DATA | TIPO | VALOR | CATEGORIA | DESCRIÇÃO")
    print("----------------------------------------------------------")

    for mov in movimentos_ordenados:
        print(f"{mov['codigoRegistro']} | {mov['data']} | {mov['tipo']} | R${mov['valor']} | {mov['categoria']} | {mov['descricao']}")

    print("")

# ------------------------------
# Relatório mensal
# ------------------------------
def relatorio(movimentos):
    try:
        mes = int(input("Mês (1-12): "))
        ano = int(input("Ano: "))
    except ValueError:
        print("Mês ou ano inválido!")
        return

    # Filtrar registros do mês/ano solicitado
    registros_mes = []
    total_entrada = Decimal("0")
    total_saida = Decimal("0")

    for mov in movimentos:
        try:
            data_mov = datetime.strptime(mov['data'], "%d/%m/%Y")
            
            # Verificar se o movimento é do mês/ano solicitado
            if data_mov.month == mes and data_mov.year == ano:
                registros_mes.append(mov)
                valor = mov['valor']
                
                if mov['tipo'] == "entrada":
                    total_entrada += valor
                else:
                    total_saida += valor
        except Exception as e:
            print(f"Erro ao processar movimento: {e}")
            continue

    if not registros_mes:
        print(f"\nNenhum registro encontrado para {mes:02d}/{ano}.\n")
        return

    saldo = total_entrada - total_saida

    registros_ordenados = ordenar_por_data(registros_mes)

    # Criar arquivo .txt
    nome = f"relatorio_{ano}_{mes:02d}.txt"

    try:
        with open(nome, "w", encoding="utf-8") as f:
            f.write(f"RELATÓRIO FINANCEIRO {mes:02d}/{ano}\n")
            f.write("="*40 + "\n\n")
            f.write(f"Entradas: R$ {total_entrada}\n")
            f.write(f"Saídas:   R$ {total_saida}\n")
            f.write(f"Saldo:    R$ {saldo}\n\n")
            f.write("LANÇAMENTOS:\n\n")

            for mov in registros_ordenados:
                f.write(f"{mov['data']} - {mov['tipo'].upper()} - R${mov['valor']} - {mov['categoria']} - {mov['descricao']}\n")

        print(f"\nRelatório gerado: {nome}\n")
    except Exception as e:
        print(f"Erro ao gerar relatório: {e}")

# ------------------------------
# Menu
# ------------------------------
def menu():
    movimentos = []
    codigoRegistro = 1
    
    opcao = "0"

    while opcao != "5":
        print("""
========= CONTROLE FINANCEIRO =========
1 - Registrar entrada
2 - Registrar saída
3 - Listar lançamentos
4 - Gerar relatório mensal (.txt)
5 - Sair
======================================
""")

        opcao = input("Escolha: ")

        if opcao == "1":
            movimentos, codigoRegistro = registrar(movimentos, codigoRegistro, "entrada")
        elif opcao == "2":
            movimentos, codigoRegistro = registrar(movimentos, codigoRegistro, "saida")
        elif opcao == "3":
            listar(movimentos)
        elif opcao == "4":
            relatorio(movimentos)
        elif opcao == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

menu()