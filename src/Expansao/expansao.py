class Expansao:
    def __init__(self, id, nome, descricao, consumo_ativacao, consumo_manutencao, feitico_expansao, alvo_feitico):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.consumo_ativacao = consumo_ativacao 
        self.consumo_manutencao = consumo_manutencao
        self.feitico = feitico
        self.alvo_feitico = alvo_feitico

    def get_id(self) -> int:
        return self.id
    
    def get_nome(self) -> str:
        return self.nome
    
    def get_descricao(self) -> str:
        return self.descricao
    
    def get_consumo_ativacao(self) -> int:
        return self.consumo_ativacao
    
    def get_consumo_manutencao(self) -> int:
        return self.consumo_manutencao
    
    def get_feitico(self):
        return self.feitico
    
    def get_alvo_feitico(self) -> str:
        return self.alvo_feitico