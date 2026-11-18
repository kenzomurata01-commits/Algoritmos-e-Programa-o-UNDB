# IMOBIKENZO 2.0 - CRUD de Imoveis com listas

imoveis = []
opcao = 0

while opcao != 7:
    print('\n===== IMOBIKENZO 2.0 =====')
    print('1 - Cadastrar imóvel')
    print('2 - Consultar todos os imóveis')
    print('3 - Atualizar imóvel')
    print('4 - Excluir imóvel')
    print('5 - Pesquisar imóvel por código')
    print('6 - Resumo dos imóveis')
    print('7 - Sair')

    entrada = input('Escolha uma opção: ').strip()
    if not entrada.isdigit():
        print('Opção inválida. Digite um número.')
        continue
    opcao = int(entrada)

    if opcao == 1:
        print('\n--- CADASTRO DE IMÓVEL ---')
        while True:
            entrada = input('Código: ').strip()
            if not entrada.isdigit() or int(entrada) <= 0:
                print('Informe um código inteiro maior que zero.')
                continue
            codigo = int(entrada)
            repetido = False
            for imovel in imoveis:
                if imovel[0] == codigo:
                    repetido = True
                    break
            if repetido:
                print('Já existe um imóvel com esse código.')
            else:
                break

        nome_imovel = input('Título do imóvel: ').strip()
        while nome_imovel == '':
            nome_imovel = input('O título é obrigatório. Digite novamente: ').strip()

        print('1 - Apartamento\n2 - Casa\n3 - Studio\n4 - Lote\n5 - Comercial')
        tipos = ['Apartamento', 'Casa', 'Studio', 'Lote', 'Comercial']
        while True:
            entrada = input('Escolha o tipo (1 a 5): ').strip()
            if entrada in ['1', '2', '3', '4', '5']:
                tipo = tipos[int(entrada) - 1]
                break
            print('Tipo inválido.')

        cep = input('CEP: ').strip()
        while cep == '':
            cep = input('Informe o CEP: ').strip()
        rua_avenida = input('Rua ou Avenida: ').strip()
        while rua_avenida == '':
            rua_avenida = input('Informe a rua ou avenida: ').strip()
        numero = input('Número (ou S/N): ').strip().upper()
        while numero == '':
            numero = input('Informe o número (ou S/N): ').strip().upper()
        complemento = input('Complemento (opcional): ').strip()
        bairro = input('Bairro: ').strip()
        while bairro == '':
            bairro = input('Informe o bairro: ').strip()

        while True:
            try:
                preco = float(input('Valor do imóvel (R$): ').strip().replace(',', '.'))
                if preco > 0:
                    break
            except ValueError:
                pass
            print('Informe um preço válido maior que zero (ex.: 350000).')

        quantidades = []
        for campo in ['quartos', 'suítes', 'banheiros', 'vagas']:
            while True:
                entrada = input('Quantidade de ' + campo + ': ').strip()
                if entrada.isdigit():
                    quantidades.append(int(entrada))
                    break
                print('Informe um número inteiro maior ou igual a zero.')
        quartos, suites, banheiros, vagas = quantidades

        disponivel = input('Disponível para venda? (sim/não): ').strip().lower()
        while disponivel not in ['sim', 'não', 'nao']:
            disponivel = input('Digite sim ou não: ').strip().lower()
        if disponivel == 'nao':
            disponivel = 'não'

        imovel = [codigo, nome_imovel, tipo, cep, rua_avenida, numero,
                  complemento, bairro, preco, quartos, suites, banheiros,
                  vagas, disponivel]
        imoveis.append(imovel)
        print('Imóvel cadastrado com sucesso!')

    elif opcao == 2:
        if len(imoveis) == 0:
            print('Nenhum imóvel cadastrado.')
        else:
            print('\n--- IMÓVEIS CADASTRADOS ---')
            for imovel in imoveis:
                print('\nCódigo:', imovel[0])
                print('Nome:', imovel[1])
                print('Tipo:', imovel[2])
                print('CEP:', imovel[3])
                print('Rua ou Avenida:', imovel[4])
                print('Número:', imovel[5])
                print('Complemento:', imovel[6])
                print('Bairro:', imovel[7])
                print('Preço: R$ {:.2f}'.format(imovel[8]))
                print('Quartos:', imovel[9])
                print('Suítes:', imovel[10])
                print('Banheiros:', imovel[11])
                print('Vagas:', imovel[12])
                print('Disponível:', imovel[13])
                print('-----------------------------')

    elif opcao == 3:
        if len(imoveis) == 0:
            print('Nenhum imóvel para atualizar.')
            continue
        entrada = input('Código do imóvel a atualizar: ').strip()
        if not entrada.isdigit():
            print('Código inválido.')
            continue
        codigo_busca = int(entrada)
        encontrado = False
        for imovel in imoveis:
            if imovel[0] == codigo_busca:
                encontrado = True
                print('Imóvel encontrado:', imovel[1])
                print('1 - Nome\n2 - Tipo\n3 - CEP\n4 - Rua ou Avenida')
                print('5 - Número\n6 - Complemento\n7 - Bairro\n8 - Preço')
                print('9 - Quartos\n10 - Suítes\n11 - Banheiros')
                print('12 - Vagas\n13 - Disponibilidade')
                campo = input('Qual campo deseja atualizar? ').strip()
                if campo == '1':
                    novo = input('Novo nome: ').strip()
                    if novo:
                        imovel[1] = novo
                    else:
                        print('Nome não pode ficar vazio.')
                        break
                elif campo == '2':
                    print('1 - Apartamento\n2 - Casa\n3 - Studio\n4 - Lote\n5 - Comercial')
                    novo = input('Novo tipo: ').strip()
                    if novo in ['1', '2', '3', '4', '5']:
                        imovel[2] = ['Apartamento', 'Casa', 'Studio', 'Lote', 'Comercial'][int(novo) - 1]
                    else:
                        print('Tipo inválido.')
                        break
                elif campo in ['3', '4', '5', '7']:
                    novo = input('Novo valor: ').strip()
                    if novo:
                        imovel[{'3': 3, '4': 4, '5': 5, '7': 7}[campo]] = novo.upper() if campo == '5' else novo
                    else:
                        print('Este campo não pode ficar vazio.')
                        break
                elif campo == '6':
                    imovel[6] = input('Novo complemento (pode ficar vazio): ').strip()
                elif campo == '8':
                    try:
                        novo = float(input('Novo preço: R$ ').strip().replace(',', '.'))
                        if novo <= 0:
                            print('O preço deve ser maior que zero.')
                            break
                        imovel[8] = novo
                    except ValueError:
                        print('Preço inválido.')
                        break
                elif campo in ['9', '10', '11', '12']:
                    novo = input('Nova quantidade: ').strip()
                    if not novo.isdigit():
                        print('Quantidade inválida.')
                        break
                    imovel[int(campo)] = int(novo)
                elif campo == '13':
                    novo = input('Disponível (sim/não): ').strip().lower()
                    if novo not in ['sim', 'não', 'nao']:
                        print('Resposta inválida.')
                        break
                    imovel[13] = 'não' if novo == 'nao' else novo
                else:
                    print('Campo inválido.')
                    break
                print('Imóvel atualizado com sucesso!')
                break
        if not encontrado:
            print('Imóvel não encontrado.')

    elif opcao == 4:
        if len(imoveis) == 0:
            print('Nenhum imóvel para excluir.')
            continue
        entrada = input('Código do imóvel a excluir: ').strip()
        if not entrada.isdigit():
            print('Código inválido.')
            continue
        codigo_busca = int(entrada)
        encontrado = False
        for indice, imovel in enumerate(imoveis):
            if imovel[0] == codigo_busca:
                encontrado = True
                confirmacao = input('Excluir ' + imovel[1] + '? (sim/não): ').strip().lower()
                if confirmacao == 'sim':
                    imoveis.pop(indice)
                    print('Imóvel excluído com sucesso!')
                else:
                    print('Exclusão cancelada.')
                break
        if not encontrado:
            print('Imóvel não encontrado.')

    elif opcao == 5:
        entrada = input('Código para pesquisar: ').strip()
        if not entrada.isdigit():
            print('Código inválido.')
            continue
        codigo_busca = int(entrada)
        encontrado = False
        for imovel in imoveis:
            if imovel[0] == codigo_busca:
                encontrado = True
                print('\nCódigo:', imovel[0])
                print('Nome:', imovel[1])
                print('Tipo:', imovel[2])
                print('CEP:', imovel[3])
                print('Rua ou Avenida:', imovel[4])
                print('Número:', imovel[5])
                print('Complemento:', imovel[6])
                print('Bairro:', imovel[7])
                print('Preço: R$ {:.2f}'.format(imovel[8]))
                print('Quartos:', imovel[9])
                print('Suítes:', imovel[10])
                print('Banheiros:', imovel[11])
                print('Vagas:', imovel[12])
                print('Disponível:', imovel[13])
                break
        if not encontrado:
            print('Imóvel não encontrado.')

    elif opcao == 6:
        disponiveis = 0
        for imovel in imoveis:
            if imovel[13] == 'sim':
                disponiveis += 1
        print('\n--- RESUMO DA IMOBILIÁRIA ---')
        print('Total de imóveis:', len(imoveis))
        print('Disponíveis para venda:', disponiveis)
        print('Indisponíveis:', len(imoveis) - disponiveis)

    elif opcao == 7:
        print('Sistema encerrado.')
    else:
        print('Opção inválida. Tente novamente.')
