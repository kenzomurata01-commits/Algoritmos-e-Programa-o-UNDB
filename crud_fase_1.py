cadastro_existe = False
codigo = 0
nome_imovel = ""
tipo = ""
cep = ""
rua_avenida = ""
numero = ""
complemento = 0
bairro = ""
preco = 0.0
quartos = 0
suites = 0
banheiros = 0
vagas = 0
disponivel = ""

opcao = 0

while opcao != 5:
    print("\n===== IMOBIKENZO =====")
    print("1 - Cadastrar imóvel")
    print("2 - Consultar imóvel")
    print("3 - Atualizar imóvel")
    print("4 - Excluir imóvel")
    print("5 - Sair")

    opcao = int(input("Escolha uma opção: "))
    if opcao == 1:
        if not cadastro_existe:
            print("\n--- CADASTRO DE IMÓVEL ---")

            print("\nTipos de imovel:")
            print("1 - Apartamento")
            print("2 - Casa")
            print("3 - Studio")
            print("4 - Lote")
            print("5 - Comercial")

            tipo_opcao = int(input("Escolha o tipo: "))

            while tipo_opcao < 1 or tipo_opcao > 5:
                print("Opção inválida! Escolha de 1 a 5.")
                tipo_opcao = input("Escolha o tipo: ")
            if tipo_opcao == 1:
                tipo = "Apartamento"
            elif tipo_opcao == 2:
                tipo = "Casa"
            elif tipo_opcao == 3:
                tipo = "Studio"
            elif tipo_opcao == 4:
                tipo = "Lote"
            elif tipo_opcao == 5:
                tipo = "Comercial"
            codigo = int(input("Código: "))
            while codigo <= 0:
                print("O campo de código não pode ficar vazio")
                codigo = int(input("Código: "))
            nome_imovel = input("Digite o título para o imóvel: ").strip()
            while nome_imovel == "":
                print("O campo de título para o imóvel deve ser preenchido")
                nome_imovel = input("Digite o título para o imóvel: ").strip()
            cep = input("CEP: ").strip()
            while cep == "":
                print("O CEP não pode ficar vazio")
                cep = input("CEP: ").strip()
            rua_avenida = input("Rua ou Avenida: ").strip()
            while rua_avenida == "":
                print("Informe a rua ou avenida")
                rua_avenida = input("Rua ou Avenida: ").strip()
            numero = input("Digite o número (ou S/N): ").strip().upper()
            while numero == "":
                print("Informe o número da rua")
                numero = input("Digite o número (ou S/N): ").strip().upper()
            complemento = input("Complemento de Localização: ").strip()
            bairro = input("Bairro: ").strip()
            while bairro == "":
                print("O espaço de bairro não pode ficar vazio")
                bairro = input("Bairro: ").strip()
            preco = float(input("Valor do imóvel: R$ "))
            while preco <= 0:
                print("O valor do imóvel não pode ser menor ou igual a zero")
                preco = float(input("Valor do imóvel: R$ "))
            quartos = int(input("Digite a quantia de quartos: "))
            while quartos < 0:
                print("O campo de quartos não pode ficar vazio")
                quartos = int(input("Digite a quantia de quartos: "))
            suites = int(input("Digite a quantia de suítes: "))
            while suites < 0:
                print("O campo de suítes não pode ficar vazio")
                suites = int(input("Digite a quantia de suítes: "))
            banheiros = int(input("Digite a quantia de banheiros: "))
            while banheiros < 0:
                print("O campo de banheiros não pode ficar vazio")
                banheiros = int(input("Digite a quantia de banheiros: "))
            vagas = int(input("Digite a quantia de vagas: "))
            while vagas < 0:
                print("O campo de vagas não pode ficar vazio")
                vagas = int(input("Digite a quantia de vagas: "))
            disponivel = input("Disponível para a venda? (sim/não): ").strip().lower()
            while disponivel != "sim" and disponivel != "nao" and disponivel != "não":
                print("Resposta inválida! Digite sim ou não.")
                disponivel = input("Disponível para a venda? (sim/não): ").strip().lower()
            cadastro_existe = True
            print("Imóvel Cadastrado com Sucesso!")
        else:
            print("Já Existe um Imóvel Cadastrado.")
    elif opcao == 2:
        if cadastro_existe:
            print("\n--- DADOS DO IMÓVEL ---")
            print("Código:", codigo)
            print("Nome do Imóvel:", nome_imovel)
            print("Tipo do Imóvel:", tipo)
            print("CEP:", cep)
            print("Rua ou Avenida:", rua_avenida)
            print("Número:", numero)
            print("Complemento:", complemento)
            print("Bairro:", bairro)
            print("Preço:", preco)
            print("Quartos:", quartos)
            print("Suítes:", suites)
            print("Banheiros:", banheiros)
            print("Vagas:", vagas)
            print("Disponível para Venda:", disponivel)
        else:
            print("Nenhum Imóvel Cadastrado.")
    elif opcao == 3:
        if cadastro_existe:
            print("\n--- ATUALIZAR IMÓVEL ---")
            print("Tipo Atual:", tipo)
            print("1 - Apartamento")
            print("2 - Casa")
            print("3 - Studio")
            print("4 - Lote")
            print("5 - Comercial")

            tipo_opcao = int(input("Novo tipo: "))

            while tipo_opcao < 1 or tipo_opcao > 5:
                print("Opção inválida! Escolha de 1 a 5.")
                tipo_opcao = input("Escolha o tipo: ")
            if tipo_opcao == 1:
                tipo = "Apartamento"
            elif tipo_opcao == 2:
                tipo = "Casa"
            elif tipo_opcao == 3:
                tipo = "Studio"
            elif tipo_opcao == 4:
                tipo = "Lote"
            elif tipo_opcao == 5:
                tipo = "Comercial"
            cep = input("CEP: ").strip()
            while cep == "":
                print("O CEP não pode ficar vazio")
                cep = input("CEP: ").strip()
            rua_avenida = input("Rua ou Avenida: ").strip()
            while rua_avenida == "":
                print("Informe a rua ou avenida")
                rua_avenida = input("Rua ou Avenida: ").strip()
            numero = input("Digite o número (ou S/N): ").strip().upper()
            while numero == "":
                print("Informe o número da rua")
                numero = input("Digite o número (ou S/N): ").strip().upper()
            complemento = input("Complemento de Localização: ").strip()
            bairro = input("Bairro: ").strip()
            while bairro == "":
                print("O espaço de bairro não pode ficar vazio")
                bairro = input("Bairro: ").strip()
            preco = float(input("Valor do imóvel: R$ "))
            while preco <= 0:
                print("O valor do imóvel não pode ser menor ou igual a zero")
                preco = float(input("Valor do imóvel: R$ "))
            quartos = int(input("Digite a quantia de quartos: "))
            while quartos < 0:
                print("O campo de quartos não pode ficar vazio")
                quartos = int(input("Digite a quantia de quartos: "))
            suites = int(input("Digite a quantia de suítes: "))
            while suites < 0:
                print("O campo de suítes não pode ficar vazio")
                suites = int(input("Digite a quantia de suítes: "))
            banheiros = int(input("Digite a quantia de banheiros: "))
            while banheiros < 0:
                print("O campo de banheiros não pode ficar vazio")
                banheiros = int(input("Digite a quantia de banheiros: "))
            vagas = int(input("Digite a quantia de vagas: "))
            while vagas < 0:
                print("O campo de vagas não pode ficar vazio")
                vagas = int(input("Digite a quantia de vagas: "))
            disponivel = input("Disponível para a venda? (sim/não): ").strip().lower()
            while disponivel != "sim" and disponivel != "nao" and disponivel != "não":
                print("Resposta inválida! Digite sim ou não.")
                disponivel = input("Disponível para a venda? (sim/não): ").strip().lower()
            print("Imóvel Atualizado com Sucesso!")
        else:
            print("Nenhum Imóvel para Atualizar.")
    elif opcao == 4:
        if cadastro_existe:
            codigo = 0
            nome_imovel = ""
            tipo = ""
            cep = ""
            rua_avenida = ""
            numero = ""
            complemento = 0
            bairro = ""
            preco = 0.0
            quartos = 0
            suites = 0
            banheiros = 0
            vagas = 0
            disponivel = ""

            cadastro_existe = False
            print("Imóvel Excluído com Sucesso!")
        else:
            print("Nenhum Imóvel para Excluir.")
    elif opcao == 5:
        print("Sistema Encerrado.")
    else:
        print("Opção Inválida. Tente Novamente.")
