from datetime import datetime
import json

def exibir_about():
    print('''\nHomestuck é uma web-comic de 2009, produzida por Andrew Hussie, no site MS Paint Adventures.
    Sua história é, basicamente, sobre a aventura de um garoto e seus amigos, enquanto eles jogam um jogo.
    E mesmo descrito no próprio site que a comic consiste em 8.000 páginas, na verdade, são mais de 16.000 :D
    Pelo seu tamanho, a comic é dividida em ATOS - e aqui, você poderá logá-los conforme for lendo!''')

def adicionar_ato(lista):
    try:
        quantidade_atos = int(input('\nInforme a quantidade de ATOS lidos: '))
    except ValueError:
        print('\nEii! Essa não é uma quantidade válida para ATOS lidos!')
        return
    if quantidade_atos <= 0:
        print('Não vamos adicionar nada, já que nada foi lido... D:')
    else:
        for i in range(quantidade_atos):
            ato = input('\nInforme o nome do ATO lido: ')
            lista.append({
                'nome': ato,
                'concluido': True,
                'historico': []
            })
            print(f'Yuppie! ATO {ato} cadastrado com sucesso! :D')

def listar_atos(lista):
    if len(lista) == 0:
        print('\nNenhum ATO foi registrado na lista ainda... D:')
    else:
        print('\nLista com os ATOS lidos até o momento: ')
        contador_atos = 1
        for ato in lista:
            status = 'sim' if ato["concluido"] else 'não'
            if ato['historico']:
                print(f'Última atualização: {ato["historico"][-1][0]}')
            print(f'{contador_atos}º ATO: {ato["nome"]} <3 Concluído: {status}')
            contador_atos += 1

def atualizar_ato(lista):
    if len(lista) == 0:
        print('\nNenhum ATO foi registrado ainda... D:')
        return

    nome = input('\nInforme o nome do ATO que deseja atualizar: ')
    ato = achar_ato(lista, nome)

    if ato is None:
        print('\nATO não encontrado! D:')
    else:
        novo_nome = input('Digite o novo nome para o ATO\nOu deixe em branco para manter o mesmo: ')
        concluido = input('O ATO está concluído? Digite com S ou N: ').upper()
        novo_status = True if concluido == 'S' else False

        if novo_nome:
            ato['nome'] = novo_nome
        ato['concluido'] = novo_status

        data = datetime.now().strftime('%d/%m/%Y %H:%M')
        ato['historico'].append((data, novo_status, ato['nome']))

        print(f'\nATO {ato["nome"]} atualizado com sucesso!')

def deletar_ato(lista):
    if len(lista) == 0:
        print('\nNenhum ATO foi registrado na lista ainda... D:')
        return

    nome = input('\nInforme o nome do ATO que deseja deletar: ')
    ato = achar_ato(lista, nome)

    if ato is None:
        print('\nATO não encontrado! D:')
    else:
        lista.remove(ato)
        print(f'\nATO {nome} removido com sucesso! :D')

def carregar_ato():
    try:
        with open('atos.json', 'r') as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return[]
    except json.JSONDecodeError:
        print('\nO arquivo está corrompido ou vazio! D:')
        return[]

def salvar_ato(lista):
    with open('atos.json', 'w') as arquivo:
        json.dump(lista, arquivo, indent=4)

atos_lista = carregar_ato()

def achar_ato(lista, nome):
    for ato in lista:
        if ato['nome'] == nome:
            return ato
    return None

while True:
    print('\n────୨ৎ──── Boas-vindas ao Homestuck Logger! ────୨ৎ────\n')
    comando = input('Para saber mais sobre - digite ABOUT \nPara sair - digite QUIT'
        '\nPara adicionar ATOS lidos - digite ADD \nPara abrir a lista dos ATOS lidos - digite LIST'
        '\nPara atualizar um ATO existente - digite UPDATE \nPara remover um ATO - digite DELETE: ').upper()

    if comando == 'ABOUT':
        exibir_about()

    elif comando == 'ADD':
        adicionar_ato(atos_lista)

    elif comando == 'LIST':
        listar_atos(atos_lista)

    elif comando == 'UPDATE':
        atualizar_ato(atos_lista)

    elif comando == 'DELETE':
        deletar_ato(atos_lista)

    elif comando == 'QUIT':
        print('\nEu sei que é longo demais, mas você poderia dar uma chancezinha! D:')
        salvar_ato(atos_lista)
        break

    else:
        print('Não compreendi... poderia digitar um comando válido?')

print('Até breve!!! :D')
input()