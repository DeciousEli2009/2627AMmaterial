'''
    Create a Pokemon
        __init__ species, level, hp, moves[]
        getMoves()
        setSpecies()
        toString __str__()
'''
class Pokemon:
    def __init__(self,species, level,hp,moves):
        self.species = species
        self.level = level
        self. hp = hp
        self.moves = moves

    def getMoves(self):
        return self. moves

    #evolve a pokemon
    def setSpecies(self,newSpecies):
        self.species = newSpecies

    def __str__(self):
        #converts a list to a string where the data is separated by a ", "
        movesFormatted = ", ".join(self.moves)
        out=self.species+"\n"
        out+=f"\t{self.level}\n"
        out+=f"\t{self.hp}\n"
        out+=f"\t{movesFormatted}"
        return out
