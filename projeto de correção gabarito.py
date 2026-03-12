gabarito = ["D","A","C","B","A","D","C","C","A","B"]
aluno = 0
print(gabarito)
for i in range(10):
    print("Digite a sua resposta: ")
    nota = input()
    if nota == gabarito[i]:
        aluno += 1
        print("esta certo!")
    else:
        print("esta errado!")
print("a nota do aluno foi: ", aluno)
        