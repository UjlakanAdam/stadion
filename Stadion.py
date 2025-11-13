class Stadion:
    def __init__(self, stadion, varos, csapszam:int, elsom, utolsom):
        self.stadion=stadion
        self.varos=varos
        self.csapszam=csapszam
        self.elsom=elsom
        self.utolsom=utolsom
    
    def __str__(self):
        return f"{self.stadion}, {self.varos}, {self.csapszam}, {self.elsom}, {self.utolsom}"