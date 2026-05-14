# O sistema começa criando duas estruturas principais que serão utilizadas
# durante toda a execução do programa. A primeira estrutura é chamada de
# "usuarios" e funciona como um local onde serão guardados os nomes de
# usuários e suas respectivas senhas. Já a segunda estrutura, chamada
# "chamados", é uma lista utilizada para armazenar todos os chamados
# técnicos criados pelos usuários do sistema.

usuarios = {} # É um dicionário onde ficam armazenados os nomes de usuários e suas respectivas senhas. 
#O nome do usuário é a chave do dicionário, enquanto a senha é o valor associado a essa chave.

chamados = [] # É uma lista onde fica armazenado cada chamado técnico criado pelos usuários do sistema.


# Esta função foi criada para garantir que o usuário digite apenas letras
# nos campos do sistema. Ela é utilizada em partes como nome do usuário,
# nome do funcionário, setor e problema. O programa ficará repetindo a
# pergunta até que a pessoa digite corretamente, evitando números e símbolos.
# O "while True" faz com que o sistema fique em repetição infinita até
# receber uma resposta válida. O comando "input" permite que o usuário
# digite informações pelo teclado. O método "replace" remove os espaços
# para facilitar a validação do texto. Já o "isalpha" verifica se existem
# apenas letras no conteúdo digitado. Caso esteja correto, o sistema
# retorna o valor digitado. Caso contrário, exibe uma mensagem de erro.

def texto(campo): # Esta função foi criada para garantir que o usuário digite apenas letras
# nos campos do sistema. Ela é utilizada em partes como nome do usuário,
# nome do funcionário, setor e problema.

    while True: # while True" faz com que o sistema fique em repetição infinita até
# receber uma resposta válida.

        valor = input(f"{campo}: ") # input permite que o usuário digite informações pelo teclado.

        if valor.replace(" ", "").isalpha(): # replace remove os espaços para facilitar a validação do texto e o isalpha verifica se 
# existem apenas letras no conteúdo digitado.

            return valor # Caso esteja correto, o sistema retorna o valor digitado.

        print("Digite apenas letras!") # Caso contrário, exibe uma mensagem de erro.


# Esta função é responsável pela criação e validação das senhas dos usuários.
# O objetivo dela é garantir uma senha minimamente segura, contendo letras
# e números ao mesmo tempo. O sistema continuará pedindo a senha até que
# ela siga essa regra. O comando "any" verifica se existe pelo menos uma
# letra e pelo menos um número dentro da senha digitada. Se as duas
# condições forem verdadeiras, a senha é aceita e retornada ao sistema.

def senha(): # Esta função é responsável pela criação e validação das senhas dos usuários.
# O objetivo dela é garantir uma senha minimamente segura, contendo letras
# e números ao mesmo tempo.

    while True:

        valor = input("Senha: ")

        letra = any(i.isalpha() for i in valor) # O comando any verifica se existe pelo menos uma
                # letra e pelo menos um número dentro da senha digitada.

        numero = any(i.isdigit() for i in valor) # O comando any verifica se existe pelo menos um número dentro da senha digitada.

        if letra and numero: # Se as duas condições forem verdadeiras, a senha é aceita e retornada ao sistema.

            return valor 

        print("A senha deve ter letras e números!") # Caso contrário, exibe uma mensagem de erro.


# Esta função realiza o cadastro de novos usuários dentro do sistema.
# Primeiro o sistema exibe uma mensagem indicando que o usuário está na
# área de cadastro. Em seguida, solicita o nome do usuário utilizando a
# função "texto", garantindo que apenas letras sejam digitadas. Depois,
# o sistema verifica se esse usuário já existe dentro do dicionário
# chamado "usuarios". Caso exista, é exibida uma mensagem informando que
# o cadastro não pode ser realizado novamente. Se o usuário ainda não
# existir, o sistema chama a função "senha" para criar uma senha válida.
# Por fim, o nome do usuário e sua senha são armazenados no dicionário.

def cadastrar():  # Esta função realiza o cadastro de novos usuários dentro do sistema.

    print("\n=== CADASTRO DE USUÁRIO ===") # Primeiro o sistema exibe uma mensagem indicando que o usuário está na área de cadastro.

    usuario = texto("Usuário") # Em seguida, solicita o nome do usuário utilizando a função "texto", 
                                    # garantindo que apenas letras sejam digitadas.

    if usuario in usuarios: # Depois, o sistema verifica se esse usuário já existe dentro do dicionário chamado "usuarios".

        print("Usuário já existe!") # Caso exista, é exibida uma mensagem informando que o cadastro não pode ser realizado novamente.

        return # Se o usuário já existir, a função é encerrada e retorna ao menu principal.

    usuarios[usuario] = senha() # Se o usuário ainda não existir, o sistema chama a função "senha" para criar uma senha válida.
                                # Por fim, o nome do usuário e sua senha são armazenados no dicionário

    print("Usuário cadastrado!") # Após o cadastro ser realizado com sucesso, 
                                # o sistema exibe uma mensagem confirmando que o usuário foi cadastrado.


# Esta função é responsável pelo login do sistema. Ela permite que apenas
# usuários cadastrados consigam acessar a área interna do programa.
# Primeiro o sistema exibe uma mensagem indicando que o usuário está na
# área de login. Depois solicita o nome do usuário e a senha. O programa
# então verifica se o nome digitado existe no dicionário de usuários e
# se a senha digitada corresponde exatamente à senha cadastrada para
# aquele usuário. Se as informações estiverem corretas, o sistema exibe
# uma mensagem de sucesso e retorna "True", indicando que o login foi
# realizado corretamente. Caso contrário, retorna "False" e exibe uma
# mensagem de erro.

def login(): # Esta função é responsável pelo login do sistema. Ela permite que apenas
        # usuários cadastrados consigam acessar a área interna do programa.

    print("\n=== ÁREA DE LOGIN ===") # Primeiro o sistema exibe uma mensagem indicando que o usuário está na área de login.

    usuario = texto("Usuário") # Depois solicita o nome do usuário utilizando a função "texto",
                                    # garantindo que apenas letras sejam digitadas.

    senha_usuario = input("Senha: ") # Em seguida, o sistema solicita a senha do usuário utilizando o comando "input",
                                    # permitindo que o usuário digite a senha pelo teclado.

    if usuario in usuarios and usuarios[usuario] == senha_usuario: # O programa então verifica se o nome digitado existe no dicionário
        # de usuários e se a senha digitada corresponde exatamente à senha cadastrada para aquele usuário.

        # o IN ´´e um operador e verifica se o valor da esquerda (usuario) existe como chave dentro do dicionário "usuarios".

        print(f"\nUsuário {usuario} logado com sucesso!") # Se as informações estiverem corretas, 
                                # o sistema exibe uma mensagem de sucesso indicando que o usuário foi logado com sucesso.

        return True # Retorna "True", indicando que o login foi realizado corretamente.

    print("Login inválido!") # Caso contrário, retorna "False" e exibe uma mensagem de erro indicando que o login foi inválido.

    return False # Retorna "False", indicando que o login não foi realizado corretamente.
 

# Esta função é responsável pela abertura de chamados técnicos dentro do
# sistema. O objetivo dela é simular um sistema de suporte utilizado em
# empresas de tecnologia. Primeiro o sistema solicita o nome do funcionário,
# depois o setor em que ele trabalha e por último o problema encontrado.
# Todas essas informações são armazenadas dentro de um dicionário chamado
# "chamado". Além disso, todo chamado começa automaticamente com o status
# "Aberto". Depois de criado, o chamado é adicionado na lista principal
# chamada "chamados", que armazena todos os registros do sistema.

def abrir_chamado(): # Esta função é responsável pela abertura de chamados técnicos dentro do sistema.

    print("\n=== ABRIR CHAMADO ===") # Isso indica que o usuário está na área de abertura de chamados.

    funcionario = texto("Funcionário") # O sistema solicita o nome do funcionário utilizando a função "texto",
                                    # garantindo que apenas letras sejam digitadas.

    setor = texto("Setor") # O sistema solicita o setor em que o funcionário trabalha.

    problema = texto("Problema") # O sistema solicita a descrição do problema encontrado.

    chamado = { # Todas essas informações são armazenadas dentro de um dicionário chamado "chamado". 
        #Além disso, todo chamado começa automaticamente com o status "Aberto".

        "funcionario": funcionario, # O campo "funcionario" recebe o valor digitado pelo usuário para o nome do funcionário.

        "setor": setor, # O campo "setor" recebe o valor digitado pelo usuário para o setor em que o funcionário trabalha.

        "problema": problema, # O campo "problema" recebe o valor digitado pelo usuário para a descrição do problema encontrado.

        "status": "Aberto" # O campo "status" é definido automaticamente como "Aberto" para indicar que o chamado foi criado, 
        # mas ainda não foi resolvido.

    }

    chamados.append(chamado) # O comando append adiciona o chamado criado na lista principal chamada "chamados", 
                                # que armazena todos os registros do sistema.

    print("Chamado aberto!") # o comando print exibe uma mensagem confirmando que o chamado foi aberto com sucesso.


# Esta função serve para listar todos os chamados cadastrados no sistema.
# Primeiro o programa verifica se existem chamados armazenados na lista.
# Caso não exista nenhum, ele exibe uma mensagem informando isso ao usuário.
# Se existirem chamados cadastrados, o sistema percorre toda a lista
# utilizando o comando "for". O "enumerate" é utilizado para gerar um
# número de identificação automático para cada chamado. Em seguida,
# o programa exibe todas as informações cadastradas, como funcionário,
# setor, problema e status do chamado.

def listar(): # Esta função serve para listar todos os chamados cadastrados no sistema.

    print("\n=== LISTA DE CHAMADOS ===") # O comando print exibe uma mensagem indicando que o usuário está na área de listagem de chamados.

    if len(chamados) == 0: # Primeiro o programa verifica se existem chamados armazenados na lista.

        print("Nenhum chamado!") # Caso não exista nenhum, ele exibe uma mensagem informando isso ao usuário.

        return # Se não existirem chamados cadastrados, a função é encerrada e retorna ao menu anterior.

    for i, c in enumerate(chamados): # O comando "for" percorre toda a lista de chamados utilizando o "enumerate", 
        # que é utilizado para gerar um número de identificação automático para cada chamado. O número de identificação 
        # é armazenado na variável "i", enquanto o conteúdo do chamado é armazenado na variável "c".  

        print(f"\nID: {i}") # O comando print exibe o número de identificação do chamado, 
            # que é gerado automaticamente pelo "enumerate" e armazenado na variável "i".

        print(f"Funcionário: {c['funcionario']}") # O comando print exibe o nome do funcionário associado ao chamado,
            # que é acessado através do dicionário "c" utilizando a chave "funcionario".

        print(f"Setor: {c['setor']}") # O comando print exibe o setor associado ao chamado,
            # que é acessado através do dicionário "c" utilizando a chave "setor".

        print(f"Problema: {c['problema']}") # O comando print exibe a descrição do problema associado ao chamado,
            # que é acessada através do dicionário "c" utilizando a chave "problema".

        print(f"Status: {c['status']}") # O comando print exibe o status do chamado,
            # que é acessado através do dicionário "c" utilizando a chave "status".


# Esta função é responsável por alterar o status de um chamado técnico.
# Primeiro ela chama a função "listar" para mostrar todos os chamados
# disponíveis. Depois disso, o sistema solicita que o usuário digite o
# ID do chamado que deseja alterar. O comando "int" transforma o valor
# digitado em número inteiro. Após isso, o programa acessa diretamente
# o chamado escolhido e modifica o campo "status" para "Resolvido".
# O bloco "try" tenta executar o código normalmente. Caso aconteça algum
# erro, como por exemplo o usuário digitar letras ao invés de números,
# o bloco "except" é executado e exibe uma mensagem de erro.

def alterar(): # Esta função é responsável por alterar o status de um chamado técnico.

    print("\n=== ALTERAR STATUS ===") # O comando print exibe uma mensagem indicando que o usuário 
                                        # está na área de alteração de status dos chamados.

    listar() # A função "listar" é chamada para mostrar todos os chamados disponíveis, 
            # permitindo que o usuário escolha qual chamado deseja alterar.

    try: # O comando "try" é responsavél por tentar executar o código normalmente. 

        i = int(input("ID do chamado: ")) # O sistema solicita que o usuário digite o ID do chamado que deseja alterar.
                                        # O comando "int" transforma o valor digitado em número inteiro e 
                                        # o input permite que o usuário digite o ID pelo teclado.

        chamados[i]["status"] = "Resolvido" # Após isso, o programa acessa diretamente o chamado escolhido utilizando 
        # o número de identificação "i" e modifica o campo "status" para "Resolvido", indicando que o chamado foi resolvido.

        print("Status alterado!") # O comando print exibe uma mensagem confirmando que o status do chamado foi alterado com sucesso.

    except: # Caso aconteça algum erro, como por exemplo o usuário digitar letras ao invés de números, 
            # o bloco "except" é executado e exibe uma mensagem de erro.

        print("Erro!") # O comando print exibe uma mensagem de erro indicando que houve um problema na alteração do status do chamado.


# Esta é a estrutura principal do sistema. O "while True" mantém o programa
# funcionando continuamente até que o usuário escolha sair. Dentro desse
# menu principal, o sistema exibe três opções: cadastrar usuário, realizar
# login ou encerrar o sistema. O usuário escolhe uma opção digitando um
# número no teclado.

while True:  # O "while True" mantém o programa funcionando continuamente até que o usuário escolha sair. 
    # O comando "while" é utilizado para criar um loop infinito, 
    # permitindo que o sistema continue executando até que o usuário decida encerrar o programa.

    print("\n================================")  # Dentro desse
# menu principal, o sistema exibe três opções: cadastrar usuário, realizar
# login ou encerrar o sistema. O usuário escolhe uma opção digitando um
# número no teclado.

    print("VOCÊ ESTÁ NO MENU PRINCIPAL") # O comando print exibe uma mensagem indicando que o usuário está no menu principal do sistema.

    print("================================")

    print("1 - Cadastrar") # O comando print exibe a primeira opção do menu principal, que é "Cadastrar", 
    # indicando que o usuário pode escolher essa opção para realizar o cadastro de um novo usuário no sistema.

    print("2 - Login") # O comando print exibe a segunda opção do menu principal, que é "Login", 
    # indicando que o usuário pode escolher essa opção para realizar o login no sistema.

    print("3 - Sair") # O comando print exibe a terceira opção do menu principal, que é "Sair", 
    # indicando que o usuário pode escolher essa opção para encerrar o sistema.

    menu = input("Escolha: ") # O comando "input" permite que o usuário digite uma opção pelo teclado,
    # e o valor digitado é armazenado na variável "menu" para ser utilizado posteriormente 
    # na estrutura de decisão que define qual ação será executada com base na escolha do usuário.


    # Se o usuário digitar 1, o sistema executa a função de cadastro.
    if menu == "1":

        cadastrar()


    # Se o usuário digitar 2, o sistema executa a função de login.
    # Caso o login seja realizado com sucesso, o usuário entra em uma
    # nova área interna do sistema, onde poderá gerenciar chamados.
    elif menu == "2": # Se o usuário digitar 2, o sistema executa a função de login.

        if login(): # O comando "if login()" verifica se a função de login retornou "True", 
            # indicando que o login foi realizado com sucesso. Caso o login seja realizado com sucesso, 
            # o usuário entra em uma nova área interna do sistema, onde poderá gerenciar chamados.

            while True: # O "while True" mantém o usuário dentro da área interna do sistema, 
                # permitindo que ele continue gerenciando chamados até que decida fazer logout.

                print("\n================================") # O comando print exibe uma linha de separação para organizar 
                                                                # visualmente a área interna do sistema.

                print("USUÁRIO LOGADO NO SISTEMA") # O comando print exibe uma mensagem indicando que o usuário está logado no sistema,
                # confirmando que ele tem acesso às funcionalidades de gerenciamento de chamados.

                print("================================") # O comando print exibe outra linha de separação para organizar
                                                                # visualmente a área interna do sistema.

                print("1 - Abrir chamado") # O comando print exibe a primeira opção do menu interno, que é "Abrir chamado",
                # indicando que o usuário pode escolher essa opção para criar um novo chamado técnico no sistema.

                print("2 - Listar chamados") # O comando print exibe a segunda opção do menu interno, que é "Listar chamados",
                # indicando que o usuário pode escolher essa opção para visualizar todos os chamados cadastrados no sistema

                print("3 - Resolver chamado") # O comando print exibe a terceira opção do menu interno, que é "Resolver chamado",
                # indicando que o usuário pode escolher essa opção para alterar o status de um chamado técnico para "Resolvido".

                print("4 - Logout") # O comando print exibe a quarta opção do menu interno, que é "Logout",
                # indicando que o usuário pode escolher essa opção para fazer logout do sistema e retornar ao menu principal.

                op = input("Escolha: ") # O comando "input" permite que o usuário digite uma opção pelo teclado,
                # e o valor digitado é armazenado na variável "op" para ser utilizado posteriormente.


                # Abre um novo chamado técnico.
                if op == "1": # Se o usuário digitar 1, o sistema executa a função "abrir_chamado" para criar um novo chamado técnico 
                            # no sistema.

                    abrir_chamado() # A chamada de função "abrir_chamado()" executa a função responsável por abrir um novo chamado técnico,
                    # permitindo que o usuário forneça as informações necessárias para criar o chamado e adicioná-lo 
                    # à lista de chamados do sistema.


                # Exibe todos os chamados cadastrados.
                elif op == "2":

                    listar() # A chamada de função "listar()" executa a função responsável por listar todos os chamados 
                    # cadastrados no sistema, permitindo que o usuário visualize as informações de cada chamado, como funcionário, setor,
                    # problema e status, facilitando o acompanhamento e gerenciamento dos chamados técnicos.


                # Resolve um chamado alterando seu status.
                elif op == "3":

                    alterar() # A chamada de função "alterar()" executa a função responsável por alterar o status de um chamado 
                    # técnico para "Resolvido", permitindo que o usuário escolha um chamado específico e atualize seu status para indicar
                    # que o chamado foi resolvido, facilitando o acompanhamento do progresso dos chamados técnicos no sistema.   


                # Faz logout do sistema e retorna ao menu principal.
                elif op == "4":

                    print("\nUsuário deslogado!") # O comando print exibe uma mensagem indicando que o usuário foi deslogado do sistema,
                    # confirmando que ele não tem mais acesso às funcionalidades de gerenciamento de chamados e retornando 
                    # ao menu principal.

                    break # O comando "break" é utilizado para encerrar o loop interno, 
                    # permitindo que o usuário saia da área interna do sistema e retorne ao menu principal.  


                # Caso seja digitada uma opção inexistente.

                else: # Caso o usuário digite uma opção inválida dentro do menu interno, 
                    # o sistema exibe uma mensagem de erro indicando que a opção escolhida não é válida,
                    # e o loop interno continua, permitindo que o usuário escolha uma opção válida para gerenciar os chamados 
                    # técnicos no sistema.

                    print("Opção inválida!") # 


    # Se o usuário digitar 3, o sistema será encerrado completamente.
    elif menu == "3": 

        print("\nSistema encerrado.")

        break # O comando "break" é utilizado para encerrar o loop principal,
        # permitindo que o programa seja finalizado e o sistema seja encerrado completamente.


    # Caso o usuário digite qualquer outra opção inválida.
    else:

        print("Opção inválida!")