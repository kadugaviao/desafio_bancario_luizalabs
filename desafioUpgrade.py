def menu():
    return """

    [d] Depositar
    [s] Sacar
    [e] Extrato
    [u] Criar usuário
    [c] Criar conta
    [l] Listar contas
    [q] Sair

    => """


def excedeu_saldo(valor, saldo):
    return valor > saldo


def excedeu_limite(valor, limite):
    return valor > limite


def excedeu_saques(numero_saques, limite_saques):
    return numero_saques >= limite_saques


def negar_deposito(valor):
    return valor <= 0


def aprova_valor(valor):
    return valor > 0


def deseja_continuar(resposta):
    return resposta == "s"


def saque_permitido(valor, saldo, extrato, numero_saques):
    saldo -= valor
    extrato += f"Saque: R$ {valor:.2f}\n"
    numero_saques += 1
    return saldo, extrato, numero_saques


def deposito_permitido(valor, saldo, extrato):
    saldo += valor
    extrato += f"Depósito: R$ {valor:.2f}\n"
    return saldo, extrato


def sacar(*, saldo, extrato, limite, numero_saques, limite_saques):
    while True:
        try:
            valor = float(input("Informe o valor do saque: "))
        except ValueError:
            print("Entrada inválida! Digite um número.")
            continue

        if excedeu_saldo(valor, saldo):
            print("Operação falhou! Você não tem saldo suficiente...")

        elif excedeu_limite(valor, limite):
            print("Operação falhou! O valor do saque excede o limite.")

        elif excedeu_saques(numero_saques, limite_saques):
            print("Operação falhou! Número máximo de saques excedido.")

        elif aprova_valor(valor):
            saldo, extrato, numero_saques = saque_permitido(
                valor, saldo, extrato, numero_saques
            )

        else:
            print("Operação falhou! O valor informado é inválido...")

        while True:
            resposta = input("Deseja realizar mais um depósito (S/N)? ").lower()

            if resposta in ["s", "n"]:
                break

            print("Entrada inválida! Digite S ou N.")

        if not deseja_continuar(resposta):
            break

    return saldo, extrato, numero_saques


def deposito(saldo, extrato, /):
    while True:
        try:
            valor = float(input("Informe o valor do depósito: "))
        except ValueError:
            print("Entrada inválida! Digite um número.")
            continue

        if negar_deposito(valor):
            print("Operação inválida! Valor inválido...")

        elif aprova_valor(valor):
            saldo, extrato = deposito_permitido(valor, saldo, extrato)

        else:
            print("Operação falhou! O valor informado é inválido...")

        while True:
            resposta = input("Deseja realizar outro deposito (S/N)? ").lower()

            if resposta in ["s", "n"]:
                break

            print("Entrada inválida! Digite S ou N.")

        if not deseja_continuar(resposta):
            break

    return saldo, extrato


def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def criar_usuario(usuarios):
    while True:
        cpf = input("Informe o CPF (utilize somente números): ").strip().replace(".", "").replace("-", "")

        for usuario in usuarios:
            if usuario["cpf"] == cpf:
                print("Usuario já cadastrado.")
                return usuarios

        nome = input("Informe o nome completo: ")
        data_nascimento = input("Informe a data de nascimento (dd/mm/aa): ")
        endereco = input("Informe o endereço (logradouro, número, bairro, cidade/sigla, estado): ")

        novo_usuario = {
            "cpf": cpf,
            "nome": nome,
            "data_nascimento": data_nascimento,
            "endereco": endereco
        }

        usuarios.append(novo_usuario)
        print(f"\nNovo usuario adicionado com sucesso: \nBem vindo {novo_usuario}!")

        return usuarios


def criar_conta_corrente(usuarios, contas):
    cpf = input("Informe o cpf do usuário: ").strip().replace(".", "").replace("-", "")

    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            numero_conta = len(contas) + 1
            nova_conta = {
                "agencia": "0001",
                "numero_conta": numero_conta,
                "usuario": usuario
            }
            contas.append(nova_conta)

            print(f"""Conta criada com sucesso!
Agência: {nova_conta["agencia"]}
Conta: {nova_conta["numero_conta"]}
Titular: {usuario["nome"]}
""")
            return contas

    print("Usuário não encontrado! Cadastre o usuário antes de criar uma conta.")
    return contas


def listar_contas(contas):
    if not contas:
        print("Nenhuma conta registrada!")
        return

    for conta in contas:
        print(f"""
==============================
Agência: {conta["agencia"]}
Número da conta: {conta["numero_conta"]}
Titular: {conta["usuario"]["nome"]}
CPF: {conta["usuario"]["cpf"]}
==============================
""")


def main():
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    LIMITE_SAQUES = 3

    usuarios = []
    contas = []

    while True:
        opcao = input(menu()).lower()

        if opcao == "d":
            saldo, extrato = deposito(saldo, extrato)

        elif opcao == "s":
            saldo, extrato, numero_saques = sacar(
                saldo=saldo,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES
            )

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "u":
            usuarios = criar_usuario(usuarios)

        elif opcao == "c":
            contas = criar_conta_corrente(usuarios, contas)

        elif opcao == "l":
            listar_contas(contas)

        elif opcao == "q":
            print("Saindo... Obrigado por usar o sistema!")
            break

        else:
            print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    main()
