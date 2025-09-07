#########################################################################
#SISTEMA DESENVOVIDO POR UHALACE DE SOUZA SANTOS
#DATA DE CRIAÇÃO: 24/08/2025
##########################################################################
#SISTEMA DE NOTA FISCAL SIMPLES
#O SISTEMA VAI GERAR UMA MINI NOTA FISCAL COM ITENS, QUANTIDADE, PREÇO UNITÁRIO, SUBTOTAL E TOTAL
#VAI PERMITIR INSERIR ITENS ATÉ O USUÁRIO DECIDIR PARAR
#VAI SALVAR A NOTA FISCAL EM UM ARQUIVO TEXTO E IMPRIMIR NA IMPRESSORA PADRÃO
#COM ELE VOCE PODE GERAR UMA NOTA FISCAL SIMPLES PARA PEQUENOS NEGÓCIOS
#COM O ARQUIVO TEXTO, VOCÊ PODE IMPRIMIR OU ENVIAR POR EMAIL OU CONVERTER EM PDFPARA TER MAIS CONTROLE

import os #importando o módulo OS para usar comandos do sistema operacional

def gerar_nota_fiscal(itens): #função para gerar a nota fiscal
    #cabeçalho da nota fiscal
    print ("Mercado Galaxy S24") #nome do estabelecimento
    print("Endereco: Rua da Rua, Numero X, Bairro R, Cidade da Cidade, Estado do Estado") #endereço fictício
    print ("CNPJ: 00.000.000/0000-00") #CNPJ fictício
    print("=============================== MINI NOTA FISCAL =============================") #linha de separação
   
    total = 0 #inicializando o total
    for item in itens: #percorrendo a lista de itens
        nome, quantidade, preco = item #desempacotando a tupla
        subtotal = quantidade * preco #calculando o subtotal
        total += subtotal #acumulando o total
        #formatando a saída para ficar bonitinha
        print(f"{nome:20} x{quantidade:<3} R$ {preco:6.2f}  Subtotal: R$ {subtotal:7.2f}")
    print("=" * 78) #linha de separação
    total_de_itens = sum(q for _, q, _ in itens) #calculando o total de itens
    print(f"TOTAL DE ITENS:       {total_de_itens:7.2f}") #formatando a saída do total de itens
    print(f"TOTAL:                R$ {total:7.2f}") #formatando o saída do total
    print("=" * 78) #linha de separação
    #agradecimento final
    print("Obrigado por usar o sistema de nota fiscal!") #mensagem de agradecimento

#criando um bloco para rodar o código apenas se for o arquivo principal
if __name__ == "__main__": 
    # Exemplo de itens: (nome, quantidade, preco)
    itens = [ ] #criando uma lista vazia para que o usuário possa inserir os itens
    #adicionar mais itens conforme necessário
    while True: #looping infinito para inserir itens até o usuário decidir parar
        nome = input("Digite o nome do item (ou 'sair' para finalizar): ") #pedindo o nome do item
        if nome.lower() == 'sair': 
            #limpar a tela
            os.system('cls' if os.name == 'nt' else 'clear') #comando para limpar a tela no Windows ou Linux/Mac
            break #se o usuário digitar 'sair', sai do loop
        try: #tratando erro de valor inválido
            quantidade = float(input(f"Digite a quantidade de {nome}: ").replace(",", ".")) #convertendo para para float e aceitando vírgula ou ponto
            preco = float(input(f"Digite o preço unitário de {nome}: ").replace(",", "."))#convertendo para float e aceitando vírgula ou ponto
            itens.append((nome, quantidade, preco)) #adicionando o item como uma tupla na lista
        except ValueError: #tratando erro de valor inválido
            print("Entrada inválida. Por favor, tente novamente.")

    # Redireciona a impressão para arquivo
    import sys #importando o módulo sys para redirecionar a saída padrão
    arquivo = "nota_fiscal.txt" #nome do arquivo onde a nota fiscal será salva
    original_stdout = sys.stdout  # salva o stdout original
    with open(arquivo, "w", encoding="utf-8") as f: #abre o arquivo para escrita
        sys.stdout = f  # redireciona o print para o arquivo
        gerar_nota_fiscal(itens) #gera a nota fiscal no arquivo
        sys.stdout = original_stdout  # volta ao stdout original

    #imprimir a nota fiscal na impressora
    if os.name == "nt":  # Windows
        os.startfile(arquivo, "print") #comando para imprimir no Windows
    else:  # Linux/Mac
        os.system(f"lp {arquivo}")#comando para imprimir no Linux/Mac

    #mostra a nota fiscal também no console
    gerar_nota_fiscal(itens)
    #espera o usuário pressionar ENTER para sair
    input("\nPressione ENTER para sair...")
