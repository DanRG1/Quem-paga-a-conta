import random

print("Bem-vindo ao jogo de aventura!")
print("Vamos descobrir quem vai pagar a conta hoje 🍻\n")

# Lê os nomes — o usuário pode separar por vírgula ou espaço
nomes = input("Digite os nomes dos amigos (separe por vírgula ou espaço): ")

# Substitui vírgulas por espaços e divide
lista_de_amigos = [nome.strip() for nome in nomes.replace(",", " ").split() if nome.strip()]

# Garante que há pelo menos um nome
if len(lista_de_amigos) == 0:
    print("Você não digitou nenhum nome!")
else:
    # Sorteia um nome aleatório
    quem_paga = random.choice(lista_de_amigos)
    print(f"\n{quem_paga} vai pagar a conta hoje! 😄")