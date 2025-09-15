confirmacao = "n"
while confirmacao == "n": 
    print("Olá! Seja bem vindo(a) ao programa CALCULO IMC. \nVamos preciso de algumas informações...")
    nome = input("Qual é o seu nome? ")
    sobrenome = input("E o sobrenome? ")
    ano_de_nascimento = int(input("Qual o ano de nascimento? "))
    idade = 2025-ano_de_nascimento
    maior_idade = idade >= 18
    altura_metro = float(input("Qual sua altura?(metros)"))
    peso = float(input("Entre com seu peso em Kg: "))

    dados_pesoais = f'Nome Completo: {nome} {sobrenome} \n Nascido em: {ano_de_nascimento}  Idade: {idade} anos'
    altura_peso = f'Sua altura é de : {altura_metro:.2f}m e seu peso é: {peso:.2f}Kg \nPor favor, confirme os dados...: (s/sim ou n/não)'
    if maior_idade==False : print("Isto significa que você não é maior de idade. Precis estar acompanhado dos responsáveis.")

    print(dados_pesoais, "\n", altura_peso)
    confirmacao = input()
    imc = float(peso / (altura_metro ** 2))
    if confirmacao == "n": print("Certo, entendi. Vamos recomeçar...")
    else: 
        apresenta_imc = f'Dados salvos com sucesso. Seu IMC é: {imc:.2f}'
        print(apresenta_imc)

print("\nObs.: o IMC tem limitações, não indica distribuição de gordura, não leva em consideração a massa muscular;")
print("não distengue sexo e etnia e é menos acurado em grupos específicos como idosos, etnia asiática,")
print("indígenas, etc.). Existem curvas para parametrização do estado nutricional para ambos os sexos e idade.\n\n")

risco_comorbidade = "nenhum"
classificacao_imc = "nenhum"
##Cassificação do IMC

if imc < 18.5 : 
    risco_comorbidade = "Baixo"
    classificacao_imc = "Abaixo do Peso"
    print("A classificação segundo seu IMC é:",classificacao_imc, "\nRisco de Comorbidades:", risco_comorbidade)
elif imc >= 18.5 and imc <= 24.99 :
    risco_comorbidade = "Médio"
    classificacao_imc = "Eutrófico"
    print("A classificação segundo seu IMC é:",classificacao_imc, "\nRisco de Comorbidades:", risco_comorbidade)
elif imc >= 25 and imc <= 29.99 :
    risco_comorbidade = "Pouco Elevado"
    classificacao_imc = "Sobrepeso"
    print("A classificação segundo seu IMC é:",classificacao_imc, "\nRisco de Comorbidades:", risco_comorbidade)
elif imc >= 30 and imc <= 34.99 :
    risco_comorbidade = "Elevado"
    classificacao_imc = "Obesidade Grau I"
    print("A classificação segundo seu IMC é:",classificacao_imc, "\nRisco de Comorbidades:", risco_comorbidade)
elif imc >= 35 and imc <= 39.99 :
    risco_comorbidade = "Muito Elevado"
    classificacao_imc = "Obesidade Grau II"
    print("A classificação segundo seu IMC é:",classificacao_imc, "\nRisco de Comorbidades:", risco_comorbidade)
elif imc <= 40 :
    risco_comorbidade = "Muitíssimo Elevado"
    classificacao_imc = "Obesidade Grau III"
    print("A classificação segundo seu IMC é:",classificacao_imc, "\nRisco de Comorbidades:", risco_comorbidade)
        
else : print("Algo deu errado. Tente novamente!")

print("\nObrigado e até logo!\n")

