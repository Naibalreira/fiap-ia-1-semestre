# ====================================== EX01 ======================================
# Crie um programa em Python que verifique se uma pessoa pode entrar em um evento 
# se for maior de 18 anos.

idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.") 
# ==================================== FIM EX01 ====================================

# ====================================== EX02 ======================================
# Crie um programa em Python que compare dois números, peça ao usuario os numeros e
# compare se eles são iguais.

numero1 = int(input("Digite um número: "))
numero2 = int(input("Digite um número: "))

if numero1 == numero2: 
  print("Os números são iguais")
else: 
  print("Os números são diferentes")
# ==================================== FIM EX02 ====================================

# ====================================== EX03 ======================================
# Crie um programa em Python que registre 3 notas de um aluno e determine 
# sua situação na disciplina, peça ao usuario as 3 notas e salve em uma lista, tire 
# a media e se for 7 ou maior ele passou na materia.

notas = []

for i in range(3): 
  nota_aluno = float(input(f"Digite a {i + 1}ª do aluno: "))
  notas.append(nota_aluno)
   
  media = sum(notas) / len(notas)

  print(f"A média do aluno foi de: {media:.2f} ")

  if media >= 7:
    print("Aprovado!")
  else:
    print("Reprovado!")
# ==================================== FIM EX03 ====================================

# ====================================== EX04 ======================================
# Crie um programa em Python que registre 5 produtos comprados em um mercado. 
# Use Listas, laço for e inputs.

lista = []

for i in range(5):
  produto = input("Adicione um produto: ")
  lista.append(produto)

  print(lista)
# ==================================== FIM EX04 ====================================

# ====================================== EX05 ======================================
# Crie um programa em Python que registre 5 números digitados pelo usuário e 
# depois mostre algumas informações sobre eles, use laço For.
# 1 - A lista completa de números
# 2 - O maior número
# 3 - O menor número
# 4 - A soma de todos os números

lista = []

for i in range(5):
  numero = float(input("Digite um número: "))
  lista.append(numero)

print(f"A lista completa de números é: {lista}")
print(f"O maior número é: {max(lista)} ")
print(f"O menor número é: {min(lista)}") 
print(f"A soma de todos os números é: {sum(lista)}") 
# ==================================== FIM EX05 ====================================

# ====================================== EX06 ======================================
# Crie um programa em Python que peça números ao usuário e some todos eles.
# Use o laço while e receba numeros ate que uma condição seja atendida.

numeros = []

while True:
    num = int(input("Digite um número (0 para encerrar): "))

    if num > 0:
        break

    numeros.append(num)

print("A soma dos números é:", sum(numeros))

# ==================================== FIM EX06 ====================================

# ====================================== EX07 ======================================
# Crie um programa em Python que simule um sistema simples de login.
# Usar um primeiro laço while para pedir o nome de usuário até que 
# o usuário digite o valor correto, faça o mesmo para a senha.



usuario_correto = "Nai"
senha_correta = "Maluca"

usuario = input("Digite o nome de usuário: ")

while usuario != usuario_correto:
    print("Usuário incorreto.")
    usuario = input("Digite o nome de usuário novamente: ")

senha = input("Digite a senha: ")

while senha != senha_correta:
    print("Senha incorreta.")
    senha = input("Digite a senha novamente: ")

print("Login realizado com sucesso!")

# ==================================== FIM EX07 ====================================

# ====================================== EX08 ======================================
# Crie um programa em Python que registre 3 notas de alunos, garantindo que 
# cada nota seja válida, use as estruturas de laço for e while.



notas = []

for i in range(3):
    nota = float(input("Digite a nota: "))

    while nota < 0 or nota > 10:
        print("Nota inválida.")
        nota = float(input("Digite uma nota entre 0 e 10: "))

    notas.append(nota)

print("Notas registradas:", notas)

# ==================================== FIM EX08 ====================================

# ====================================== EX09 ======================================
# Crie um programa em Python que registre números digitados pelo usuário e 
# conte quantos são positivos. Use o laço while para registrar todas as entradas
# depois use o laço for para percorrer toda a lista e fazer a contagem.



numeros = []

while True:
    entrada = input("Digite um número ou fim para encerrar: ")

    if entrada == "fim":
        break

    numero = int(entrada)
    numeros.append(numero)

positivos = 0

for numero in numeros:
    if numero > 0:
        positivos += 1

print("Números digitados:", numeros)
print("Quantidade de números positivos:", positivos)


# ==================================== FIM EX09 ====================================

# ====================================== EX10 ======================================
# Crie um programa em Python que registre as notas de 3 alunos em 4 provas usando
# uma matriz (lista de listas), calcule a media de cada aluno.
# Use seu conhecimento de laços para cumprir a tarefa.

notas = []

for aluno in range(3):
    notas_aluno = []

    print("Aluno", aluno + 1)

    for prova in range(4):
        nota = float(input("Digite a nota da prova: "))
        notas_aluno.append(nota)

    notas.append(notas_aluno)

for aluno in range(3):
    soma = 0

    for nota in notas[aluno]:
        soma += nota

    media = soma / 4

    print("Média do aluno", aluno + 1, ":", media)
# ==================================== FIM EX10 ====================================