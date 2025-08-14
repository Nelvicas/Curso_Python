# las tuplas no se pueden modificar
# se usan parentesis   ()


settings = ("localhost", 3306, True)

print(settings)
print(type(settings))

print("---------")

print(settings[0])
print(settings[1])
print(settings[2])





#  se puedem crear tuplas con o sin parentesis 

numbers = 1,     # tuple
#numbers = 1, 2, 3, 4, 5  #tuple

print(numbers)
print(type(numbers))





# desempaquetado de tuplas 


course = (
    "Python", "Django", "Ruby", "Rubu on Rails", "Mysql"
)

var1 = course[0]
var2 = course[1]
var3 = course[2]
var4 = course[3]
var5 = course[4]

print(
    var1, var2, var3, var4, var5
)




var1, var2, *sub_curses, last_value = course

print(
    var1, var2, sub_curses, last_value
)