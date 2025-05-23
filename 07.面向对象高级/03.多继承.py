class Animal:
    def run(self):
        print('animal is runing')
class Yellow:
    def color(self):
        print('color is yellow')
class Cat(Animal,Yellow):
    pass
c1 =Cat()
c1.run()
c1.color()
