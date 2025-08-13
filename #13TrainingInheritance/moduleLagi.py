class Hero():
    def __init__(self,nama):
        self.health_pool = [0,100,200,300,400,500]
        self.attack_pool = [0,10,20,30,40,50]
        self.armor_pool = [0,1,2,3,4,5]
        self.__nama = nama
        self.__exp = 0
        self.__level = 0

    def statistik(self):
        print("{} \n\tlevel: {} \n\thealth: {} \n\tattack: {} \n\tarmor: {}".format(
            self.__nama,
            self.__level,
            self.__health,
            self.__attack,
            self.__armor
        ))

    @property
    def health_pool(self):
        pass

    @property
    def attack_pool(self):
        pass

    @property
    def armor_pool(self):
        pass

    @property
    def levelUp(self):
        pass

    @property
    def getExp(self):
        pass

    @health_pool.setter
    def health_pool(self,input):
        self.__health_pool = input

    @attack_pool.setter
    def attack_pool(self,input):
        self.__attack_pool = input

    @armor_pool.setter
    def armor_pool(self,input):
        self.__armor_pool = input

    @getExp.setter
    def getExp(self,input):
        self.__exp += input
        if(self.__exp >= 100):
            self.levelUp = self.__exp//100
            self.__exp %= 100

    @levelUp.setter
    def levelUp(self,addLevel):
        self.__level += addLevel
        self.__health = self.__health_pool[self.__level]
        self.__attack = self.__attack_pool[self.__level]
        self.__armor = self.__armor_pool[self.__level]

class heroTank(Hero):
    def __init__(self, nama):
        super().__init__(nama)
        self.health_pool = [0,50,100,150,200,250]
        self.attack_pool = [0,10,20,30,40,50]
        self.armor_pool = [0,1,2,3,4,5]
        self.levelUp = 1


class heroMage(Hero):
    def __init__(self, nama):
        super().__init__(nama)
        self.health_pool = [0,100,200,300,400,500]
        self.attack_pool = [0,15,30,45,60,75]
        self.armor_pool = [0,1,2,3,4,5]
        self.levelUp = 1


# mage = heroMage("xavier")
