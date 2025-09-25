#Strigs "Hello" 
# Subscription
print("Hello"[4])
print("Hello"[-4])
print(len("Hello"))

#Integer
print(123 + 456)

#Large Numbers
print(123_456_789)
print(123456789)

#Float = Floating Point Number
print(3.14159)

#Boolean
print(True)
print(False)

print(type(123.34)) #mostra o tipo do dado 
print(type(123))
print(type("123.34"))
print(type(False))

############

#converter tipos de argumentos
print(int("234") + int("345"))

int()
float()
str()
bool()

print ("Number of letters in your name: " + (str(len(input("Enter your name ")))))

name_person = input("Enter your name ")
size_name_person = len(name_person)
print ("Number of letters in your name: " + str(size_name_person))

############

#operadores matematicos
print("my age is " + str(20))
print(456 + 21)
print(7-3)
print(5/3) #resultado float
print(5 // 3) #resultado int
print(2 ** 3) #potencia = 2^3

score = 0
score += 2 #adiciona esse valor e atribui ao resultado anterior
print(score)
score -= 3
print(score)
score *= 2
print(score)
score /= 4
print(score)

#f score
name = input("Digite seu nome ")

print(f"Seja bem-vinda ao curso, {name}")
