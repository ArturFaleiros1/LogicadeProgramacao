'''
Sistema de veiculos - em json
'''
import os
import time
import json

ARQUIVO = 'carros.json'

#carrega o arquivo

if os.path.exists(ARQUIVO):
    with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
        carros = json.load(arquivo)
else:
    carros = []


#descobrir o ID
if carros:
    proximo_id = max(carros['id'] for carro in carros) + 1
else:
    proximo_id = 1

os.system('cls')

while True:
    print("====== Sistema de carros ======")
    print('1 - Cadastrar carro')
    print('2 - Listar carros')
    print('3 - Atualizar carro')
    print('4 - Deletar carro')
    print('0 - Sair')


    opcao = input("Escolha uma opção: ")

    # Criar
    if opcao == '1':
        modelo = input("Digite o modelo do carro: ").title()
        preco = float(input("Digite o preço do carro: "))
        marca = input("Digite a marca do carro: ").title()

        carro = {
            'id'     : proximo_id,
            'modelo' : modelo,
            'preco'  : preco,
            'marca'  : marca
        }

        carros.append(carro)
        
        with open(ARQUIVO, 'w', encoding='utf-8') as arquivo:
            json.dump(carros, arquivo, indent=4, ensure_ascii=False)

        proximo_id +=1
        print('Carro cadastrado com sucesso')
    elif opcao == '2':
        os.system('cls')
        if not carros:
            print('Nenhum veículo cadastrado')
        else:
            print('\n Lista de veículos')
        for carro in carros:
            print(
        f"ID: {carro['ID']} | "
        f"Preço: {carro['preco']} | "
        f"Marca: {carro['marca']}"
    )
    
    if opcao == '3':
        if not carros:
            print("Nenhum carro cadastrado.")
            continue
        else:
            print("\nLista de carros:")
            for carro in carros:
                print(f"ID: {carro['id']}, Modelo: {carro['modelo']}, Preço: R${carro['preco']:.2f}, Marca: {carro['marca']}")

            id_busca = int(input("Digite o ID do carro para atualizar: "))
            encontrado = False

            for carro in carros:
                if carro['id'] == id_busca:
                    novo_modelo = input('Digite o novo modelo: ').title()
                    novo_preco = float(input('Digite o novo preço: ')).replace(',' '.')
                    nova_marca = input('Digite a nova marca: ').title()

                    carro['modelo'] = novo_modelo
                    carro['preco'] = novo_preco
                    carro['marca'] = nova_marca
            with open(ARQUIVO, 'w', encoding ='utf-8') as arquivo:
                json.dump(carros, arquivo, arquivo, indent=4, ensure_ascii=False)
            print("Carrp atualizao com sucesso!")
            encontrado = True
        if not encontrado:
            print('Carro Não encontrado!')

    if opcao == 4:
        if not carros:
            print("Nenhum carro cadastrado.")
            continue
        else:
            print("\nLista de carros:")
            for carro in carros:
                print(f"ID: {carro['id']}, Modelo: {carro['modelo']}, Preço: R${carro['preco']:.2f}, Marca: {carro['marca']}")

            id_busca = int(input("Digite o ID do carro para deletar: "))
            encontrado = False

            carros.remove(carro)
            with open(ARQUIVO, 'w', encoding ='utf-8') as arquivo:
                json.dump(carros, arquivo, arquivo, indent=4, ensure_ascii=False)
            print("Carro deletado com sucesso!")
            encontrado = True
        if not encontrado:
            print('Carro Não encontrado!')

# Sair
    elif opcao == '0':
        print("Saindo do sistema...")
        time.sleep(2)
        total = 20
        for i in range(total + 1):
            porcentagem = (i / total) * 100
            barra = "✅" * i + "-" * (total - i)
            print(f'\r[{barra}] {porcentagem:.2f}%', end="")
            time.sleep(0.3)
        break