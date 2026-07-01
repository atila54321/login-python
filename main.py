usuarios = []

while True:
    print("\n==== SISTEMA DE LOGIN ====")
    print("1 - Cadastrar usuário")
    print("2 - Fazer login")
    print("3 - Alterar senha")
    print("4 - Excluir usuário")
    print("5 - Listar usuários")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "":
        print("❌ Digite uma opção!")
        continue

    if opcao == "1":
        usuario = input("Digite o nome de usuário: ").strip()

        if usuario == "":
            print("❌ O usuário não pode ficar vazio!")
            continue

        senha = input("Digite a senha: ").strip()

        if senha == "":
            print("❌ A senha não pode ficar vazia!")
            continue

        if len(senha) < 4:
            print("❌ A senha deve ter pelo menos 4 caracteres!")
            continue

        existe = False

        for u in usuarios:
            if u["usuario"].lower() == usuario.lower():
                existe = True
                break

        if existe:
            print("❌ Usuário já cadastrado!")
        else:
            usuarios.append({
                "usuario": usuario,
                "senha": senha
            })

            print("✅ Usuário cadastrado com sucesso!")

    elif opcao == "2":
        usuario = input("Usuário: ").strip()
        senha = input("Senha: ").strip()

        if usuario == "" or senha == "":
            print("❌ Preencha todos os campos!")
            continue

        login_sucesso = False

        for u in usuarios:
            if u["usuario"] == usuario and u["senha"] == senha:
                login_sucesso = True
                break

        if login_sucesso:
            print("✅ Login realizado com sucesso!")
        else:
            print("❌ Usuário ou senha incorretos!")

    elif opcao == "3":
        usuario = input("Digite o usuário: ").strip()

        if usuario == "":
            print("❌ Usuário inválido!")
            continue

        nova_senha = input("Digite a nova senha: ").strip()

        if nova_senha == "":
            print("❌ A nova senha não pode ficar vazia!")
            continue

        if len(nova_senha) < 4:
            print("❌ A senha deve ter pelo menos 4 caracteres!")
            continue

        encontrado = False

        for u in usuarios:
            if u["usuario"].lower() == usuario.lower():
                u["senha"] = nova_senha
                encontrado = True

                print("✅ Senha alterada com sucesso!")
                break

        if not encontrado:
            print("❌ Usuário não encontrado!")

    elif opcao == "4":
        usuario = input("Digite o usuário que deseja excluir: ").strip()

        if usuario == "":
            print("❌ Usuário inválido!")
            continue

        encontrado = False

        for u in usuarios:
            if u["usuario"].lower() == usuario.lower():
                usuarios.remove(u)
                encontrado = True

                print("✅ Usuário removido com sucesso!")
                break

        if not encontrado:
            print("❌ Usuário não encontrado!")

    elif opcao == "5":
        print("\n==== USUÁRIOS CADASTRADOS ====")

        if len(usuarios) == 0:
            print("Nenhum usuário cadastrado.")
        else:
            print(f"Total de usuários cadastrados: {len(usuarios)}\n")

            for u in usuarios:
                print(f"Usuário: {u['usuario']}")

    elif opcao == "6":
        print("Encerrando sistema...")
        break

    else:
        print("❌ Opção inválida!")