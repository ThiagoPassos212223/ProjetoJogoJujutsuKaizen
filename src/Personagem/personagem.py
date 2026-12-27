class Personagem:
    def __init__(self, id, nome, categoria, controlador, vida_maxima, energia_maxima, vigor_maximo, refino, energia_reversa, poder, forca, destreza, lista_feiticos, lista_shikigamis, lista_movimentos, lista_expansoes):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.controlador = controlador
        self.vida = self.vida_maxima = vida_maxima
        self.energia = self.energia_maxima = energia_maxima
        self.vigor = self.vigor_maximo = vigor_maximo
        self.refino = refino
        self.energia_reversa = energia_reversa
        
        self.poder = poder
        self.forca = forca
        self.destreza = destreza

        self.lista_efeitos_status = []

        self.lista_feiticos = []
        self.lista_shikigamis = []
        self.lista_movimentos = []
        self.lista_expansoes = []
    
    def get_id(self) -> int:
        return self.id
    
    def get_nome(self) -> str:
        return self.nome

    def get_vida(self) -> int:
        return self.vida

    def set_vida(self, modificador) -> None:
        vida_temporaria = self.vida + modificador
        if vida_temporaria > self.vida_maxima:
            self.vida = self.vida_maxima
        else:
            self.vida += vida_temporaria

    def get_energia(self) -> int:
        return self.energia

    def set_energia(self, modificador) -> None:
        energia_temporaria = self.energia + modificador
        if energia_temporaria > self.energia_maxima:
            self.energia = self.energia_maxima
        else:
            self.energia += energia_temporaria
    
    def get_vigor(self) -> int:
        return self.vigor

    def set_vigor(self, modificador) -> None:
        vigor_temporaria = self.vigor + modificador
        if vigor_temporaria > self.vigor_maxima:
            self.vigor = self.vigor_maxima
        else:
            self.vigor += vigor_temporaria

    def get_refino(self) -> int:
        return self.refino
    
    def get_energia_reversa(self) -> bool:
        return self.energia_reversa

    def get_poder(self) -> int:
        return self.poder
    
    def get_forca(self) -> int:
        return self.forca
    
    def get_destreza(self) -> int:
        return self.destreza

    def get_lista_efeitos(self) -> list:
        return self.lista_efeitos_status
    
    def get_lista_feiticos(self) -> list:
        return self.lista_feiticos
    
    def get_lista_shikigamis(self) -> list:
        return self.lista_shikigamis
    
    def get_lista_movimentos(self) -> list:
        return self.lista_movimentos

    def get_lista_expansoes(self) -> list:
        return self.lista_expansoes