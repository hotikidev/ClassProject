# #=================CLASS Project this is a sample of class to save a data like name and health=================

class Player:
    pass
player1 = Player()

player1.name = 'alix'
player1.health = 100

print(player1.name)
print(player1.health)


# #============================MORE ADVANCED WITH MAGIC METHOD===============================
class Player:

    def __init__(self,name,helth):
        self.name = name
        self.helth = helth

player1 = Player('alex',80)

player2 = Player('john',75)

print(player1.name)
print(player2.name)

#=============================SAVING DATAs LIKE NAME AND AGE FOR PYTHON BACKEND===================================
class Data:
    def __init__(self,name,age):
        self.name = name
        self.age = age

Alexdata = Data('Alex smith ' ,30)


print(Alexdata.name)
print(Alexdata.age)

#=================================Created by BEEcore Github = @hotikidev============================
print('Follow me on Github !!! @hotikidev ')