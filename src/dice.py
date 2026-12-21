import random

'''
The dice information refers to anything the might be a dice, dices are in format D6/D3. 
The parser should be able to take 1D6 or D6 as inputs, as well as multiples and additions
such as 2d6+1D3.
To keep format readable I think I'll force some formatting rules, such as no lower cases or smth.
'''

class Dice:
    def __init__(self, count: int, sides: int, modifier: int):
        self.count = count
        self.sides = sides
        self.modifier = modifier
        self.validator()

    def __eq__(self, other):
        return (self.count, self.sides, self.modifier) == (other.count, other.sides, other.modifier)

    def __repr__(self):
        return f"Dice(count={self.count}, sides={self.sides}, modifier={self.modifier})"

    def validator(self):
        # First, no fun allowed, bools are a weird edge case that i ain't buying
        if isinstance(self.modifier, bool):
            raise ValueError("Dude/dudette/duthem, please if you want to write a 1 write a 1, don't True me pls")

        # Second, check if they are all int, otherwise value error
        if not isinstance(self.count, int) or not isinstance(self.sides, int) or not isinstance(self.modifier, int):
            raise ValueError("One or more variables are not of valid type (int)")

        # Count and sides can never be negative (no -2D6, no D-6)
        if self.count < 0 or self.sides < 0:
            raise ValueError(f"Count and sides can't be negative, got count={self.count}, sides={self.sides}")

        # If there are dice, they need at least 1 side (no D0, can't roll it)
        if self.count >= 1 and self.sides < 1:
            raise ValueError(f"Dice need at least 1 side, got count={self.count}, sides={self.sides}")

        # An empty dice (0, 0, 0) is not allowed
        if self.count == 0 and self.sides == 0 and self.modifier == 0:
            raise ValueError("Empty dice (0, 0, 0) is not allowed")

    def roll(self):
        result = 0

        if self.count == 0:
            result = self.modifier
        else:
            for _ in range(self.count):
                result += random.randint(1, self.sides)

            result += self.modifier

        if result < 0:
            result = 0
                
        return result

    @classmethod
    def parse(cls, info): # IMPORTANT! Since this is a class method, the first input is not self, but cls, and the return must be a instance of the class, since parse cant modify any dices.
        # First, no fun allowed, bools are a weird edge case that i ain't buying
        if isinstance(info, bool):
            raise ValueError("Dude/dudette/duthem, please if you want to write a 1 write a 1, don't True me pls")
        
        # If it aint a bool (weird exception tbh), we check if its an int
        if isinstance(info, int):
            return Dice(0, 0, info)

        # Then if its a string we will try to parse it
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
                if len(split_str) != 2:
                    raise ValueError("Multiple +'s spotted, check your syntax")
                modifier = int(split_str[1])
                dice_str = split_str[0]
            elif '-' in dice_str:
                split_str = dice_str.split('-')
                if len(split_str) != 2:
                    raise ValueError("Multiple -'s spotted, check your syntax")
                modifier = int(split_str[1])*-1
                dice_str = split_str[0]

            split_str = dice_str.split("D")
            if len(split_str) != 2:
                raise ValueError("Multiple D's spotted, check your syntax") 
            
            if split_str[0] == '':
                count = 1
            else:
                count = int(split_str[0])
    
            sides = int(split_str[1])

            return Dice(count, sides, modifier)

        # Otherwise value error
        else:
            raise ValueError("Invalid dice type")

D6 = Dice(1,6,0)
D3 = Dice(1,3,0)