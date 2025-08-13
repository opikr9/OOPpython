class main: #-> ini template
    pass

    def __init__(self, nama, angka): #object1 -> self nama -> argument -> ini object
        # print("Setiap inisialisasi object baru __init__ dijalankan")
        self.name = nama
        self.number = angka
        print(f"ini self: {self.name,self.number}\n")

object1 = main("OpikR",9) #-> membuat object baru / menginsialisasi main
print(f"ini object1: {object1.name,object1.number}")

object2 = main("Adios",8)
print(f"ini object1: {object2.name,object2.number}")

# mirip function 