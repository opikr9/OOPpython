class a:
    def show(self):
        print("method A")

class b(a):
     def show(self):
        print("method b")
        

class c(a):
    def show(self):
        print("method C")

class diamond(b,c):
     def show(self):
        print("method d")

objek = diamond()
# diamond.show()
help(objek)