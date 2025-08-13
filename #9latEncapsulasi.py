class Hero:
    __jumlah = 0

    def __init__(self,nama,attack,defend,hp):
        self.__nama = nama
        self.__attackStandar = attack
        self.__defendStandar = defend
        self.__hpStandar = hp
        self.__level = 1
        self.__exp = 0

        self.__attackUp = self.__attackStandar * self.__level
        self.__defendUp = self.__defendStandar * self.__level
        self.__hpUp = self.__hpStandar * self.__level

        self.__hpStandar = self.__hpUp
        Hero.__jumlah += 1
        
    def info(self):
        return "nama: {} \nattack: {}\ndefend: {}\nhp: {}".format(self.__nama,self.__attackUp,self.__defendUp,self.__hpUp)
    
    @property
    def getExp(self):
        pass

    @getExp.setter
    def getExp(self,ExpUp):
        self.__exp += ExpUp
        if(self.__exp >= 100):
            print(f"level up",self.__nama)
            self.__level += 1
            # self.__exp -= 100 #menyesuaikan jika ingin xp pas / kurang lebih

            self.__attackUp = self.__attackStandar * self.__level
            self.__defendUp = self.__defendStandar * self.__level
            self.__hpUp = self.__hpStandar * self.__level

    def AttackS(self,enemy):
        self.getExp = 50

nolan = Hero("nolan",250,100,200)
hayabusa = Hero("hayabusa",250,100,200)
nolan.AttackS(hayabusa)
nolan.AttackS(hayabusa)
print(nolan.info())