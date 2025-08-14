# Operadores  Logicos 

# and, or , not 


number_one = 10
number_two = 20

result =(
  True
    and number_one != number_two
    and number_one < 100
    and number_two > 200
)

print(result)

result =(
  True
    or number_one != number_two
    or number_one < 100
    or number_two > 200
)

print(result)

print(not not not result)