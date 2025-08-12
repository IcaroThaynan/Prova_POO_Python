class Material():
    def __init__(self,nome,tipo):
        self.nome = nome
        self.tipo = tipo
        self._disponivel = True
        self.responsavel = None
    def emprestar(self,usuario):
        if self._disponivel:
            self._disponivel = False
            self.responsavel = usuario
        

class Livro(Material):
    def __init__(self,nome, tipo):
        super().__init__(nome ,tipo)
    def emprestar(self):
        if (self._disponivel == True):
            print(f"O livro {self.nome} foi emprestada com sucesso!!")
            self._disponivel = False

class Artigo(Material):
    def __init__(self,nome, tipo):
        super().__init__(nome ,tipo)
    def emprestar(self):
        print(f"O Artigo {self.nome} Não pode ser emprestado!")
            

class Revista(Material):
    def __init__(self,nome, tipo):
        super().__init__(nome ,tipo)
    def emprestar(self):
        if (self._disponivel == True):
            print(f"a Revista {self.nome} foi emprestada com sucesso!!")
            self._disponivel = False

class Usuario():
    def __init__(self,nome, tipo, senha):
        self.nome = nome
        self.tipo = tipo
        self.__senha = senha
    def get_senha(self):
        return self.__senha

class Leitor(Usuario):
    def __init__(self,nome,tipo,senha):
        super().__init__(nome,tipo,senha)

class Administrador(Usuario):
    def __init__(self,nome,tipo,senha):
        super().__init__(nome,tipo,senha)
            
        
class Biblioteca():
   
    def __init__(self):
        self.material = []
        self.lista_usuario = []
        self.historico = []
## Exibe materiais disponiveis para emprestimo
    def exibir_disponivel(self):
        if(len(self.material)== 0 ):
            print("Não há materiais disponiveis no momento")
        else:
            print("Os Materiais disponiveis são: ")
            for i in self.material:
                if(i._disponivel):
                    print(f"{i.nome} ---> {i.tipo}")

## Adiciona materiais SE for ADMINISTRADOR
    def add_material(self,materiais,usuario):
        if isinstance(usuario,Administrador):
            self.material.append(materiais)
            print("MATERIAL CADASTRADO COM SUCESSO!!!")
        else:
            print("Desculpe, apenas Administradores podem cadastrar!")

## Adiciona usuario
    def add_usuario(self,usuarios):
        self.lista_usuario.append(usuarios)
## Exibir usuarios cadastrados
    def exibir_usuarios(self):
        for u in self.lista_usuario:
            print(f"{u.nome} ---> {u.tipo}")
## Exibir materiais emprestados
    def exibir_emprestados(self):
        if(len(self.material)==0):
            print("Não há material emprestado!")
        else:
            print("Materiais emprestados:")
            encontrou = False  # Controle para saber se encontrou algum
            for m in self.material:
                if not m._disponivel:  # Está emprestado
                    print(f"{m.nome} ---> {m.tipo}")
                    encontrou = True
            if not encontrou:
                print("Nenhum material está emprestado no momento.")
## Exibir histórico de emprestimos e devolução
    def exibir_historico(self):
        if(len(self.historico)==0):
            print("Não há histórico disponível.")
        else:
            print("*** HISTÓRICO DE EMPRÉSTIMO ***")
            for acao,usuario, material in self.historico:
                print(f"{usuario} ---> {material} --->{acao}" )
## Empresta os materiais e não empresta ARTIGOS
    def emprestar_material(self,usuario):
        
        if(len(self.material)== 0):
            print("Material não encontrado!!")
        else:
            self.exibir_disponivel() 
            nome_material = input("Digite o nome do material que deseja: ")

            for m in self.material:
                if m.nome.lower() == nome_material.lower():
                    if m._disponivel:
                        m.emprestar()
                        if not isinstance(m,Artigo):
                            self.historico.append(("Emprestimo",usuario.nome, m.nome))
                    else:
                        print(f"Este material ja está emprestado!")
                    return
        
## Realiza devolução dos materiais emprestados
    def devolver_material(self, usuario):
        if (len (self.material)==0):
            print("Material não encontrado ou não está emprestado")
        else:
            self.exibir_emprestados()
            
            devolver = input("Qual você deseja realizar a devolução: ")
            for material in self.material:
                if( devolver.lower() == material.nome.lower()):    
                    if(not material._disponivel):
                        if material.responsavel == usuario:  # Só devolve se for o mesmo usuário
                            material._disponivel = True
                            material.responsavel = None
                            self.historico.append(("Devolução",usuario.nome, material.nome))
                            print(f"Devolução do {material.nome} realizada!")
                        else:
                            print("Esse material pertence a outro usuario")
                            return
                    else:
                        print(f"O material {material.nome} já se encontra disponivel")
                    return
        

def login(biblioteca):
    if(len(biblioteca.lista_usuario) == 0):
        print ("Não há usuarios cadastrados!!!")
    else: 
        tentativas_max = 3
        tentativas = 0

        while tentativas < tentativas_max: ## Teste de tentativas de login
            username = input("===- Usuário: ")
            senha = input("===- Senha: ")
            # Verifica se o usuário existe e se a senha está correta
            for usuario in biblioteca.lista_usuario:
                if usuario.nome == username and str(usuario.get_senha()) == senha:
                    print(f"Bem-vindo, {username}!")
                    return usuario
                
            print("Usuário ou senha incorretos.\n")
            tentativas += 1
    
        print("Número máximo de tentativas alcançado. Acesso bloqueado.")
        return None

if __name__ == "__main__":

    biblioteca = Biblioteca()
    controle = 1
    while(controle != 0):
        
        print("|============================|")
        print("|   1 - Cadastrar Usuario    |")
        print("|   2 - Fazer login          |")
        print("|   0 - Fechar aplicação     |")
        print("|============================|")
        controle = int(input(" "))

        if(controle == 1):
            nome = input("Digite o nome do usuario: ")
            tipo = int(input("1- Administrador\n2- Leitor\n"))
            senha = int(input("Digite sua senha númerica: "))

            if(tipo != 1 and tipo !=2):
                tipo = int(input("Tipo de usuario incorreto:\n1- Administrador\n2- Leitor\n"))
            if(tipo == 1):
                biblioteca.add_usuario(Administrador(nome,"Administrador",senha))
            if(tipo == 2):
                biblioteca.add_usuario(Leitor(nome,"Leitor",senha))
        if(controle == 2):
            
            usuario_logado = login(biblioteca)
            if(usuario_logado != None):
                c = 10  
                while(c != 0):
                    if usuario_logado:
                        print(f"Tipo de usuário logado: {usuario_logado.tipo}")
                        print("|=============================================|")
                        print("|        1 - Adicionar Material               |")
                        print("|        2 - Realizar emprestimo de Material  |")
                        print("|        3 - Histórico de emprestimo          |")
                        print("|        4 - Devolver material                |")
                        print("|        5 - Exibir materiais                 |")
                        print("|        6 - Exibir materiais emprestados     |")
                        print("|        7 - Exibir usuarios cadastrados      |")
                        print("|        0 -     VOLTAR                       |")
                        print("|=============================================|")
                        c = int(input(" "))
                        if( c == 1):
                            print("|===================|")
                            print("|    1 - Livro      |")
                            print("|    2 - Artigo     |")
                            print("|    3 - Revista    |")
                            print("|===================|")
                            tipo = int(input(""))
                            if(tipo == 1):
                                nome = input("Digite o nome do Livro: ")
                                biblioteca.add_material(Livro(nome,"Livro"),usuario_logado)
                            elif(tipo == 2):
                                nome = input("Digite o nome do Artigo: ")
                                biblioteca.add_material(Artigo(nome,"Artigo"), usuario_logado)
                            elif(tipo == 3):
                                nome = input("Digite o nome da Revista: ")
                                biblioteca.add_material(Revista(nome,"Revista"), usuario_logado)
                            else:
                                print("Opção inválida. Encerrando!!")
                                break
                        if( c == 2):
                            biblioteca.emprestar_material(usuario_logado)
                        if(c == 3):
                            biblioteca.exibir_historico()
                        if(c == 4):
                            biblioteca.devolver_material(usuario_logado)
                        if(c == 5):
                            biblioteca.exibir_disponivel()
                        if(c == 6):
                            biblioteca.exibir_emprestados()
                        if(c == 7):
                            biblioteca.exibir_usuarios()