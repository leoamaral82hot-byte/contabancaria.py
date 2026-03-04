tipo_conta = input("Digite o tipo de conta (corrente, poupança ou salário): ").lower()
valor_movimentacao = float(input("Digite o valor da movimentação: "))
if tipo_conta == "corrente":
    tarifa = max(0.005 * valor_movimentacao, 5.00)
elif tipo_conta == "poupança":
    tarifa = max(0.003 * valor_movimentacao, 2.00)
elif tipo_conta == "salário":
    tarifa = max(0.001 * valor_movimentacao, 1.00)
else:
    print("Tipo de conta inválido. Por favor, digite 'corrente', 'poupança' ou 'salário'.")
    tarifa = None
if tarifa is not None:
    print(f"Tipo de conta: {tipo_conta.capitalize()}")
    print(f"Valor da movimentação: R${valor_movimentacao:.2f}")
    print(f"Valor da tarifa a ser paga: R${tarifa:.2f}")
