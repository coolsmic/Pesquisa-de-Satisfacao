## contadores
contadorExcelente = 0
contadorRuim = 0

## coleta de informações
for i in range (10):
    nome = input("Digite o seu nome: ")
    idade = int(input("Digite a sua idade:"))
    opiniaoUsr = int(input("Digite o número correspondente à sua satisfação com o atendimento, sendo: 1. EXCELENTE, 2. BOM, 3. RUIM : "))
    print("Obrigado por participar da nossa pesquisa, ", nome, "!")
    if opiniaoUsr == 1:
        contadorExcelente += 1
    elif opiniaoUsr == 3:
        contadorRuim += 1

## saída

verResult = input("Deseja ver os resultados da pesquisa? (SIM para ver, NÃO para fechar o programa): ")

if verResult == "SIM":
 print("O número de pessoas que avaliaram o atendimento como: RUIM foi: ", contadorRuim)
 print("O número de pessoas que avaliaram o atendimento como: EXCELENTE foi: ", contadorExcelente)

else: 
     print("Até a próxima")
