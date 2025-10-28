def lerNota(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Digite um valor numérico.")

def continuar():
    while True:
        resposta = input("Deseja continuar? (S/N): ").upper()
        if resposta == 'N':
            return False
        elif resposta == 'S':
            return True
        else:
            print("Resposta inválida.")

while True:
    with open('notas.txt', 'a') as arquivo:
        nome = input('Informe o nome do aluno: ')
        n1 = lerNota('Informe a nota 1: ')
        n2 = lerNota('Informe a nota 2: ')
        n3 = lerNota('Informe a nota 3: ')
        arquivo.write(f"{nome},{n1},{n2},{n3}\n")
    if not continuar():
        break

with open('notas.txt', 'r') as arquivo:
    linhas = arquivo.readlines()

for linha in linhas:
    dados = linha.strip().split(',')
    nome = dados[0]
    media = (float(dados[1]) + float(dados[2]) + float(dados[3])) / 3
    if media >= 7:
        with open('aprovados.txt', 'a') as arq:
            arq.write(f"{nome},{media:.2f},Aprovado\n")
    elif media >= 5:
        with open('exame.txt', 'a') as arq:
            arq.write(f"{nome},{media:.2f},Em exame\n")
    else:
        with open('reprovados.txt', 'a') as arq:
            arq.write(f"{nome},{media:.2f},Reprovado\n")

with open('exame.txt', 'r') as arquivo:
    linhas = arquivo.readlines()

for linha in linhas:
    dados = linha.strip().split(',')
    nome = dados[0]
    mediaAnterior = float(dados[1])
    notaExame = lerNota(f"Informe a nota do exame para {nome}: ")
    mediaFinal = (mediaAnterior + notaExame) / 2
    if mediaFinal >= 5:
        with open('aprovados.txt', 'a') as arq:
            arq.write(f"{nome},{mediaFinal:.2f},Aprovado após exame\n")
    else:
        with open('reprovados.txt', 'a') as arq:
            arq.write(f"{nome},{mediaFinal:.2f},Reprovado após exame\n")

print("\nLISTA FINAL DE ALUNOS:\n")

with open('aprovados.txt', 'r') as arquivo:
    for linha in arquivo:
        print(linha.strip())

with open('reprovados.txt', 'r') as arquivo:
    for linha in arquivo:
        print(linha.strip())
