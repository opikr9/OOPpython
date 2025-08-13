# inheritance / turunan terdiri dari:
# super class sbg induk parent
# sub class sbg child parent

class Hero:

    def __init__(self,nama,attack,defend):
        self.__nama = nama
        self.__attack = attack
        self.__defend = defend

    # @property
    def getInfo(self):
        return "nama: {}\nattack: {}\ndefend: {}".format(self.__nama,self.__attack,self.__defend)

class HeroTank(Hero):
    pass

class HeroMM(Hero):
    pass

Mage = Hero("Xavier",150,50)
Tank = HeroTank("Atlas",100,220)
MM = HeroMM("Beatrix",250,50)

print(f"{Mage.getInfo()}\n")
print(f"{Tank.getInfo()}\n")
print(MM.getInfo())