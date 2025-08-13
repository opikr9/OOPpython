class Hero:

    def __init__(self,nama,attack,defend):
        self.__nama = nama
        self.__attack = attack
        self.__defend = defend

    # @property
    def getInfo(self):
        return "nama: {}\nattack: {}\ndefend: {}".format(self.__nama,self.__attack,self.__defend)

class HeroTank(Hero):
    def __init__(self,nama):
        super().__init__(nama,100,250)
        super().getInfo()

class HeroMM(Hero):
    def __init__(self,nama):
        super().__init__(nama,250,100)
        super().getInfo()

Mage = Hero("Xavier",150,50)
Tank = HeroTank("Atlas")
MM = HeroMM("Beatrix")

print(f"{Mage.getInfo()}\n")
print(f"{Tank.getInfo()}\n")
print(MM.getInfo())