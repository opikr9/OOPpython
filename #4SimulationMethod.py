class HeroMobileLegend:
    pass

    def __init__(self,nama,attack,defend,hp):
        self.nama = nama
        self.attack = attack
        self.defend = defend
        self.hp = hp

    def culik(self, assmusuh):
        print(self.nama,"menculik",assmusuh.nama)
        assmusuh.diculik(self, self.attack)

    def diculik(self, assmusuh, dmgmusuh):
        print(self.nama,"diculik",assmusuh.nama)
        dmgDiterima = dmgmusuh/self.defend
        print("damage diterima:", dmgDiterima)
        self.hp -= dmgDiterima
        print("sisa nyawa",self.nama,self.hp)

nolan = HeroMobileLegend("nolan",250,100,200)
helcurt = HeroMobileLegend("helcurt",200,100,200)

nolan.culik(helcurt)
print("\n")
helcurt.culik(nolan)