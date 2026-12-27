class Efeito:
    def __init__(self, id, nome, descricao, duracao_minima, duracao_maxima, categorias_atributos_impactados):
        self.id = id
        self.nome = nome
        self.descricao = descricao

        self.duracao_minima = duracao_minima
        self.duracao_maxima = duracao_maxima

        self.categorias_atributos_impactados = categorias_atributos_impactados
    
    def get_id(self):
        return self.id
    
    def get_nome(self):
        return self.nome
    
    def get_descricao(self):
        return self.descricao
    
    def get_duracao_minima(self):
        return self.get_duracao_minima
    
    def get_duracao_maxima(self):
        return self.get_duracao_maxima

    def get_categorias_atributos_impactados(self):
        return self.categorias_atributos_impactados