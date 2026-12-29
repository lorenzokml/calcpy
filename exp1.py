def calculadora():
    historico = []

    while True:
        print("\n=== CALCULADORA ===")
        print("1 - Soma (+)")
        print("2 - Subtração (-)")
        print("3 - Multiplicação (*)")
        print("4 - Divisão (/)")
        print("5 - Potência (^)")
        print("6 - Porcentagem (num1% de num2)")
        print("7 - Ver Histórico")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("Encerrando...")
            break

        if opcao == "7":
            print("\n--- HISTÓRICO ---")
            if not historico:
                print("Nenhum cálculo realizado ainda.")
            else:
                for item in historico:
                    print(item)
            continue

        if opcao not in ["1", "2", "3", "4", "5", "6"]:
            print("Opção inválida! Tente novamente.")
            continue

        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Erro: digite apenas números válidos.")
            continue

        if opcao == "1":
            res = num1 + num2
            registro = f"{num1} + {num2} = {res}"
        elif opcao == "2":
            res = num1 - num2
            registro = f"{num1} - {num2} = {res}"
        elif opcao == "3":
            res = num1 * num2
            registro = f"{num1} * {num2} = {res}"
        elif opcao == "4":
            if num2 == 0:
                print("Erro: não é possível dividir por zero.")
                continue
            res = num1 / num2
            registro = f"{num1} / {num2} = {res}"
        elif opcao == "5":
            res = num1 ** num2
            registro = f"{num1} ^ {num2} = {res}"
        elif opcao == "6":
            res = (num1 / 100) * num2
            registro = f"{num1}% de {num2} = {res}"

        print(f"Resultado: {res}")
        historico.append(registro)

calculadora()
