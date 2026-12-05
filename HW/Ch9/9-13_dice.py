from random import randint


class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_dice(self):
        for i in range(10):
            self.roll_dice = randint(1, self.sides)
            print(self.roll_dice)

die_1 = Die(6)
print("6-sided die:") 
die_1.roll_dice()

die_2 = Die(10)
print("10-sided die:") 
die_2.roll_dice()

die_3 = Die(20)
print("20-sided die:")
die_3.roll_dice()