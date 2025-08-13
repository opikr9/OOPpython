class HeroMLBB:

    def __init__(self,nama):
        self.attackBasic = [0,100,200,300,400,500]
        self.defendBasic = [0,10,20,30,40,50]
        self.hpBasic = [0,100,200,300,400,500]
        self.__nama = nama
        self.__level = 0
        self.__exp = 0

    def statistik(self):
        print("{}\n\tlevel: {}\n\tattack: {}\n\tdefend: {}\n\thp: {}\n\t".format(
            self.__nama,
            self.__level,
            self.__attack,
            self.__defend,
            self.__hp
            )
        )

    @property
    def attackBasic(self):
        pass

    @property
    def defendBasic(self):
        pass

    @property
    def hpBasic(self):
        pass

    @property
    def levelUp(self):
        pass

    @property
    def getExp(self):
        pass

    @attackBasic.setter
    def attackBasic(self,input):
       self.__attackBasic = input

    @defendBasic.setter
    def defendBasic(self,input):
        self.__defendBasic = input

    @hp_Basic.setter
    def hp_Basic(self,input):
        self.__hpBasic = input
    
    @getExp.setter
    def getExp(self,addExp):
        self.__exp += addExp
        if(self.__exp >= 100):
            self.levelUp = self.__exp//100
            self.__exp %= 100

    @levelUp.setter
    def levelUp(self,addLevel):
        self.__level += addLevel
        self.__attack = self.__attack_Basic[self.__level]
        self.__defend = self.__defend_Basic[self.__level]
        self.__hp = self.__hp_Basic[self.__level]

class heroMage(HeroMLBB):
    def __init__(self, nama):
        super().__init__(nama)
        self.attack_Basic = [0,100,250,300,450,500]
        self.defend_Basic = [0,10,20,30,49,50]
        self.hp_Basic = [0,100,200,300,400,500]
        self.levelUp = 1

class heroTank(HeroMLBB):
    def __init__(self, nama):
        super().__init__(nama)
        self.attack_Basic = [0,100,250,300,450,500]
        self.defend_Basic = [0,10,20,30,40,50]
        self.hp_Basic = [0,50,100,200,250,400]
        self.levelUp = 1

