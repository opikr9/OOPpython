# method di python ada interaksi(object dengan client) dan interaktif(object dengan object)
class Hero:
    jumlah_hero = 0

    def __init__(self,nama,attack,defend):
        self.name = nama
        self.Attackk = attack
        self.Defend = defend
        Hero.jumlah_hero += 1

    # void function, method tanpa return
    def callName(self):
        print(f"Perkenalkan namaku {self.name}")

    # method dengan argument
    def minAtk(self,minA):
        self.Attackk -= minA

    # method dengan return
    def minDef(self):
        return self.Defend

hero1 = Hero("renner",900,200)
hero2 = Hero("tharz",300,1000)

print(hero1.__dict__)
print(hero2.__dict__)

# void func
hero1.callName()
hero2.callName()

# method argument
hero1.minAtk(100)
print(hero1.Attackk)

# method return
print(hero2.minDef())