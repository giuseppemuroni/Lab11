from dataclasses import dataclass

@dataclass
class Stazione:

    id : str
    nome: str
    localita: str
    altitudine : float
    binari : float
    attiva: False

    def __str__(self):
        return f"{self.id}-{self.nome} - {self.localita} - {self.altitudine} - {self.binari} - attività: {self.attiva}"

    def __hash__(self):
        return hash(self.id)