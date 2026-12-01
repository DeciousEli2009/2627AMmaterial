'''
    Create
    Read
    Update
    Delete

    with open("filename","mode") as alias:
        do everything
        alias.close()

    rest of the program

    mode =  (r)ead (+) do more with the +
            (w)rite (+)   create a new file or overwrite a file
            (a)ppend  adds items to the end of file
            (x)ecute or create a brand new file
'''

###  CREATE  ###
with open("pokedex.txt","w") as file:    #w mode will overwrite and create
    file.write("1,Pikachu,50\n")
    file.write("2,Pidgey,15\n")

#with open("pokedex.txt","w") as file:    #x mode will create and write if not there
#file.write("3,Nidoran,20\n")  #cannot run this line because out of indentation, the file is closed

###  READ  ###
with open("pokedex.txt","r") as pokedex:
    dataFromFile = pokedex.readlines()   #readlines returns a list of the file
    datas = pokedex.read()                  #read returns what the file looks like exactly

print(dataFromFile)
print(datas)

###  UPDATE  ###
#this is cleaning which should be done outside of the with open()
row = dataFromFile[0].split(",")
#pokemonName = row[1]
row[1]="Raichu"
#print(row)
dataToWrite = ','.join(row) + str(dataFromFile[1:])[2:len(dataFromFile[1])]
#print(dataToWrite)

with open("pokedex.txt","w") as file:    #even when updating all you're doing is overwriting/creating
    file.write(dataToWrite)

### DELETE ###
with open("pokedex.txt","r") as file:
    file = file.readlines()
    print(file.pop())
    newData = file

with open("pokedex.txt","w") as file:
    file.write(newData[0])





