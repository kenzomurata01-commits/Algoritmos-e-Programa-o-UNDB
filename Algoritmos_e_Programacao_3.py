nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
notas = [nota1, nota2, nota3]
maior_nota = max(notas)
soma_notas = sum(notas)
quantidade_notas = len(notas)
media = soma_notas / quantidade_notas
if media >= 7.0:
    status = "Aprovado"
elif media >= 5.0:
    status = "Substitutiva"
else:
    status = "Reprovado"
print("--- RESULTADOS ---")
print(f"Maior Nota: {maior_nota}")
print(f"Média Calculada: {media}")
print("Status do Aluno: " + status)
