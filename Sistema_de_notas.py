# Programa de Cadastro Escolar
 
quantidade_alunos = int(input("Quantos alunos deseja cadastrar? "))

for i in range(quantidade_alunos):
    print(f"\n--- Cadastro do {i+1}º aluno ---")
    nome = input("Nome do aluno: ")
    
    nota1 = float(input("Digite a nota 1: "))
    nota2 = float(input("Digite a nota 2: "))
    nota3 = float(input("Digite a nota 3: "))
    
    media = (nota1 + nota2 + nota3) / 3
    
    if media >= 7.0:
        situacao = "Aprovado"
    elif media >= 5.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"
        
    
    aluno = [nome, nota1, nota2, nota3, media, situacao]
    turma.append(aluno)

 print("\n" + "="*30)
print("BOLETIM DA TURMA")
print("="*30)

for aluno in turma:
     print(f"Aluno: {aluno[0]}")
    print(f"Notas: {aluno[1]:.1f}, {aluno[2]:.1f}, {aluno[3]:.1f}")
    print(f"Média: {aluno[4]:.1f}")
    print(f"Situação: {aluno[5]}")
    print("-" * 20)