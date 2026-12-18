
'''
The dice information refers to anything the might be a dice, dices are in format D6/D3. 
The parser should be able to take 1D6 or D6 as inputs, as well as multiples and additions
such as 2d6+1D3.
To keep format readable I think I'll force some formatting rules, such as no spaces between dices or smth.

'''

class Dice:
    def __init__(self, count, sides, modifier):
        self.count = count
        self.sides = sides
        self.modifier = modifier

    def __eq__(self, other):
        return (self.count, self.sides, self.modifier) == (other.count, other.sides, other.modifier)

    def __repr__(self):
        return f"Dice(count={self.count}, sides={self.sides}, modifier={self.modifier})"
    
    @classmethod
    def parse(cls, info): # IMPORTANT! Since this is a class method, the first input is not self, but cls, and the return must be a instance of the class, since parse cant modify any dices.
        # First we check if its an int
        if isinstance(info, int):
            return Dice(0, 0, info)

        # # Then if its a string we will try to parse it
        # elif isinstance(info, str):
        #     dice_str = info
        #     split_dice = dice_str.split("D")
        #     if split_dice[0] == '':
        #         split_dice[0] = 1
        #     if '+' not in split_dice[1]:
        #         return Dice(int(split_dice[0]), int(split_dice[1]), 0)
        #     else:
        #         split_modifier = split_dice[1].split('+')

        #         return

        # The upper part is the first version, lets improve on it
        elif isinstance(info, str):
            dice_str = info
            count = 0
            sides = 0
            modifier = 0

            if "D" not in dice_str:
                modifier = int(dice_str)
                return Dice(count, sides, modifier)
            
            if '+' in dice_str:
                split_str = dice_str.split('+')
                modifier = int(split_str[1])
                dice_str = split_str[0]
            elif '-' in dice_str:
                split_str = dice_str.split('-')
                modifier = int(split_str[1])*-1
                dice_str = split_str[0]

            split_str = dice_str.split("D")

            if split_str[0] == '':
                count = 1
            else:
                count = int(split_str[0])
            
            sides = int(split_str[1])

            return Dice(count, sides, modifier)

            
        else:
            raise ValueError("Invalid dice type")

D6 = Dice(1,6,0)
D3 = Dice(1,3,0)