class Twin:
    def __init__(self):
        self.health=100

    def update(self,v):
        self.health -= v*2
        return self.health
