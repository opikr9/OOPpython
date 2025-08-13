class hero:

    def __init__(self,nama,attack,defend):
        self.__nama = nama
        self.__attack = attack
        self.__defend = defend
        self.__statistik = "nama: {} \n\tattack: {}".format(self.__nama,self.__attack)

    @property #indikasi 
    def getStatistik(self):
        return self.__statistik
    
    @property
    def defend(self):
        pass

    @defend.getter
    def defend(self):
        return self.__defend
    
    @defend.setter
    def defend(self, input):
        self.__defend = input
    
spiderman = hero("miles morales",240,80)
print(spiderman.getStatistik)
print(spiderman.defend)
spiderman.defend = 90
print(spiderman.defend)