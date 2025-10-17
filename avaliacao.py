# Você deve criar um programa para uma escola que permita ao professor cadastrar vários alunos. O programa deverá solicitar o nome do aluno e 3 notas (de 0 a 10). Ao final, ele deve calcular a média de cada aluno, determinar sua situação ("Aprovado", "Recuperação" ou "Reprovado") e exibir um boletim completo para a turma.

# ### Requisitos Funcionais:

# 1. O programa deve primeiro perguntar quantos alunos serão cadastrados.
# 2. Use um laço de repetição (`for` ou `while`) para solicitar os dados de cada aluno.
# 3. Para cada aluno, o programa deve pedir o **nome** e **três notas**. Armazene esses dados de forma organizada, utilizando uma lista principal para guardar os dados da turma.
# 4. Após coletar os dados de um aluno, calcule sua **média**.
# 5. Use uma estrutura condicional (`if`, `elif`, `else`) para determinar a **situação** do aluno com base nas seguintes regras:
#     - **Aprovado:** Média >= 7.0
#     - **Recuperação:** Média >= 5.0 e < 7.0
#     - **Reprovado:** Média < 5.0
# 6. Ao final do cadastro de todos os alunos, o programa deve exibir um resumo da turma, mostrando o nome, as notas, a média e a situação de cada aluno.

quantidade_alunos = int(input("Digite a quantidade de alunos que serão cadastrados: "))
turma = []

for i in range(quantidade_alunos):
    print(f"Número-Aluno: {i + 1}")
    nome = input("Nome do aluno: ")

    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))

    media = (nota1 + nota2 + nota3) / 3

    if media >= 7:
        situacao = "APROVADO"
    elif media >= 5:
        situacao = "RECUPERAÇÃO"
    else:
        situacao = "REPROVADO"

    aluno = [nome, [nota1, nota2, nota3], media, situacao]
    turma.append(aluno)

print("""
        ========================
           Boletim dos Alunos
        ========================
""")

for aluno in turma:
    print(f"Nome: {aluno[0]}")
    print(f"Notas: {aluno[1]}")
    print(f"Média: {aluno[2]:.1f}")
    print(f"Situação: {aluno[3]}")
