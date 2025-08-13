class HeroMM:
    def tipeMM(self,tipe):
        self.tipe = tipe

    def getTipe(self):
        print(self.tipe)

class counterHero:
    def tipeCounter(self,counter):
        self.counter = counter

    def getCounter(self):
        print(self.counter)

class Hero(HeroMM,counterHero):
    def __init__(self,nama,attack):
        self.nama = nama
        self.attack = attack


brody = Hero("Brody",255)
brody.tipeMM("burst")
brody.tipeCounter("Kadita/mage suppress")

print(brody.__dict__)
brody.getTipe()
brody.getCounter()