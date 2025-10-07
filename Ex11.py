cliente = input("informe o nome do cliente: ")
ano_de_nasc = int(input("digite o ano de nascimento: "))
idade = 2025 - ano_de_nasc
if idade >= 18:
    print("acesso liberado")
    