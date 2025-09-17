class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos."

class Estudante(Pessoa):
    def __init__(self, nome, idade, curso):
        super().__init__(nome, idade)
        self.curso = curso

    def apresentar(self):
        return f"Olá, meu nome é {self.nome}, tenho {self.idade} anos e curso {self.curso}."

estudante = Estudante("João", 20, "Engenharia")
print(estudante.apresentar())