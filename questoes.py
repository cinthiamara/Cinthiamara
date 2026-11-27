# =====================================
# QUESTÃO 0 - Ler 10 números inteiros
# =====================================
numeros = []

for i in range(10):
    num = int(input("Digite um número: "))
    numeros.append(num)

print("Números:", numeros)

# =====================================
# QUESTÃO 1 - Substituir funcionário
# =====================================
funcionarios = ["Ana", "João", "Maria", "Pedro", "Lucas"]

print(funcionarios)

posicao = int(input("Número do funcionário (1 a 5): "))
novo = input("Nome do novo funcionário: ")

funcionarios[posicao - 1] = novo

print("Escala final:", funcionarios)

# =====================================
# QUESTÃO 2 - Ordem inversa
# =====================================
numeros = []

for i in range(10):
    num = float(input("Digite um número: "))
    numeros.append(num)

numeros.reverse()

print("Ordem inversa:", numeros)

# =====================================
# QUESTÃO 3 - Notas e média do aluno
# =====================================
nome = input("Nome do aluno: ")
notas = []

for i in range(4):
    nota = float(input("Digite a nota: "))
    notas.append(nota)

media = sum(notas) / 4

print("Aluno:", nome)
print("Notas:", notas)
print("Média:", media)

# =====================================
# QUESTÃO 4 - Lista de convidados
# =====================================
convidados = ["Ana", "Maria", "João", "Pedro", "Lucas"]

print(convidados)

nome = input("Nome do novo convidado: ")
posicao = int(input("Posição para inserir: "))

convidados.insert(posicao, nome)

print("Lista atualizada:", convidados)

# =====================================
# QUESTÃO 5 - Separar pares e ímpares
# =====================================
numeros = []
pares = []
impares = []

for i in range(20):
    num = int(input("Digite um número: "))
    numeros.append(num)

    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print("Todos os números:", numeros)
print("Pares:", pares)
print("Ímpares:", impares)

# =====================================
# QUESTÃO 6 - Remover tarefa concluída
# =====================================
tarefas = ["Estudar", "Ler", "Limpar", "Cozinhar", "Treinar"]

print(tarefas)

posicao = int(input("Número da tarefa concluída (1 a 5): "))

tarefas.pop(posicao - 1)

print("Lista atualizada:", tarefas)

# =====================================
# QUESTÃO 7 - Intercalar dois vetores
# =====================================
vetor1 = []
vetor2 = []
vetor3 = []

for i in range(10):
    num = int(input("Digite um número do vetor 1: "))
    vetor1.append(num)

for i in range(10):
    num = int(input("Digite um número do vetor 2: "))
    vetor2.append(num)

for i in range(10):
    vetor3.append(vetor1[i])
    vetor3.append(vetor2[i])

print("Vetor 1:", vetor1)
print("Vetor 2:", vetor2)
print("Vetor 3:", vetor3)

# =====================================
# QUESTÃO 8 - Remover produto da lista
# =====================================
produtos = ["Arroz", "Feijão", "Leite", "Pão", "Açúcar", "Café"]

print(produtos)

nome = input("Qual produto deseja remover? ")

produtos.remove(nome)

print("Lista atualizada:", produtos)

# =====================================
# QUESTÃO 9 - Ordenar tempos
# =====================================
tempos = []

for i in range(6):
    tempo = float(input("Digite o tempo do corredor: "))
    tempos.append(tempo)

tempos.sort()

print("Tempos em ordem:", tempos)
