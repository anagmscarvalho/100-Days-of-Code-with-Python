print("Hello World\nHello World\nHello World")
#ERROR de Sintaxe = esquecer os "", por exemplo
#ERROR de Indentação = dar espaços indesejados no código

print("Hello" + " Ana") #string concatenation
print("Hello " + "Amanda")
print("Hello" + " " + "Pedro")

#print("Notes from Day 1")
#print("The print statement is used to output strings")
#print("Strings are strings of characters")
#print("String Concatenation is done with the + sign")
#print("New lines can be created with a \ and the letter n")

name1 = input("Qual é o seu nome?\n")
print("Olá " + input("Qual é o seu nome?"))

print("Hello" + input("User_input1") + "!") #desafio 3

nCel = input("Digite o seu numero de celular ")
print("seu numero é:" + nCel)
print(len(nCel)) #printar o tamanho da string/ ou
print(len("seu número é:" + nCel)) #todo o input/ ou
print(len(input("User_input2")))

nCel = 7846553768
print(nCel) #atualização da variável

username = input("digite o nome do seu pai: ")
length = len(username)
print(length)
