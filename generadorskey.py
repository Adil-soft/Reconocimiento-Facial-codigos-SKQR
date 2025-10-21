import random


class SecurityKey:
    def __init__(self, modulo, semilla):
        self.base = modulo
        self.k = random.randint(1, 100)
        self.x_n = [0] * 2
        self.x_n[0] = semilla
        self.sk = 0

    def generadorsk(self):
        if self.x_n[1] == 0:
            self.sk = self.x_n[0] + self.k * self.base
            print(self.sk)
            print(self.sk % self.base)
        else:
            self.sk = self.x_n[1] + self.k * self.base
            print(self.sk % self.base)
            self.x_n[0] = self.x_n[1]
            self.x_n[1] = self.sk

    def VerificarCodigo(self):
        if self.sk % self.base == self.x_n[0]:
            print("correcto")


sk = SecurityKey(30, 14)
sk.generadorsk()
sk.VerificarCodigo()
