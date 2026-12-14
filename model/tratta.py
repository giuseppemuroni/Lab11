
from dataclasses import dataclass
@dataclass
class Tratta():
    id : str
    id_stazione1: str
    id_stazione2: str
    distanza : float
    tipo : str
    durata : int
    anno: str

    def __str__(self):
        return f"{self.id_stazione1}-{self.id_stazione2}"

    def __hash__(self):
        return hash((self.id_stazione1, self.id_stazione2))
