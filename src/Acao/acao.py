class Acao:
    def __init__(self, id, nome, categoria, descricao, fonte, consumo, precisao, acerto_garantido, lista_efeitos_alvo, lista_efeitos_usuario):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.descricao = descricao
        self.fonte = fonte
        self.consumo = consumo
        self.precisao = precisao
        self.acerto_garantido = acerto_garantido

        self.lista_efeitos_alvo = lista_efeitos_alvo
        self.lista_efeitos_usuario = lista_efeitos_usuario

    def get_id(self) -> int:
        return self.id
    
    def get_nome(self) -> str:
        return self.nome
    
    def get_categoria(self) -> str:
        return self.categoria
    
    def get_descricao(self) -> str:
        return self.descricao
    
    def get_fonte(self) -> int:
        return self.fonte
    
    def get_consumo(self) -> int:
        return self.consumo
    
    def get_precisao(self) -> int:
        return self.precisao
    
    def get_acerto_garantido(self) -> bool:
        return self.acerto_garantido
    
    def get_lista_efeitos_alvo(self) -> list:
        return self.lista_efeitos_alvo
    
    def get_lista_efeitos_usuario(self) -> list:
        return self.lista_efeitos_usuario