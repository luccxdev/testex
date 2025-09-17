class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos."
    
class Atleta(Pessoa):
    def __init__(self, nome, idade, modadelidade):
        super().__init__(nome, idade)
        self.modalidade = modadelidade
    
    def apresentar(self):
        info_pessoa = super().apresentar()
        print(f"{info_pessoa} Sou um atleta de {self.modalidade}.")

class equipe:
    def __init__(self, nome_equipe,):
        self.nome_equipe = nome_equipe
        self.lista_atletas = []

    def adicionar_atleta(self, atleta):
        self.lista_atletas.append(atleta)
        return True
    
    def lista(self):
        for atleta in self.lista_atletas:
            print(atleta.apresentar())
              
    def contar(self):
        return len(self.lista_atletas)
    
alt_1 = Atleta("João", 25, "Futebol")
alt_2 = Atleta("Maria", 22, "Natação")

eq1 = equipe("Time A")
eq1.adicionar_atleta(alt_1) 
eq1.adicionar_atleta(alt_2)

eq1.lista()
print(eq1.contar())