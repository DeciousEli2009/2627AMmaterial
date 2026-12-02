from Pokemon import Pokemon

pokedex = []

#read in the data from the file
#    open("filename.type","MODE")
with open("151Pokemon.txt","r") as file:
    #r is for read only
    lines = file.readlines()     #puts the entire file into lines

#save the data to a pokedexList
for eachLine in lines[1:]:         #lines is a list, therefore I can still do the [] stuff
    #       string.rstrip.split
    # rstrip -> strip any tailing blank space
    # split -> split the string based on ","
    parts = eachLine.rstrip().split(",")
    #print(parts[5:])  #list

    pokedex.append(Pokemon(parts[0],parts[3],parts[4],parts[5:]))

#functions

#mainLoop
#print out eachItem in pokedexList
print(f"Total Pokemon Imported: {len(pokedex)}")

#for eachPokemon in pokedex:
#    print(eachPokemon)
'''
    Ask the user for a pokemon, if they ask for one in the db
    output:
        level species has the following attacks
            attack1
            attack2
            attack3

    no need to loop the program until they say quit, just 
        one time is necessary
'''

userPokemon = input("pick a pokeemon")




