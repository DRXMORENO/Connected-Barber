from assets.portfolio import Portfolio
from assets.atores.ator import Ator

class Funcionario(Ator):
    def __init__(self, nome, data_de_nascimento, senha, telefone, email,
                 fotos=None, descricao=None):
        super().__init__(nome, data_de_nascimento, senha, telefone, email)
        self.portfolio = None
        if fotos is not None:
            self.portfolio = Portfolio(fotos, descricao)

    def Criarportfolio(self, fotos, descricao):
        self.portfolio = Portfolio(fotos, descricao)

    def Adicionarimagem(self, fotos):
        self.portfolio.Adicionar_imagem(fotos)

    def Remover_imagem(self, fotos):
        self.portfolio.Remover_imagem(fotos)

    def Realizar_agendamento(self, cliente, servicos, data_horario, situacao):
        ...
        # em desenvolvimento(falta a conexão com o banco)

    def Concluir_agendamento(self, cliente, servicos, data_horario, situacao):
        ...
        # em desenvolvimento(falta a conexão com o banco)

    def Adicionar_preferencia(Cliente, Preferencia):
        Cliente.Adicionar_preferencia(Preferencia)

