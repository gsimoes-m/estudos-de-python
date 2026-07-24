username = input("Digite o seu nome de usuario: ")

if len(username) > 12:
    print("Seu nome de usuário não pode conter mais de 12 caracteres")
elif username.find(" ") != -1 :
    print("Seu nome de usuário não pode conter espaçoes vazios")
elif not username.isalpha():
    print("Seu nome de usuário não pode conter números")
else: 
    print(f"Seja bem vindo, {username}")
