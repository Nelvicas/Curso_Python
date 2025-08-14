#  slicing [start:end]
# slicing [:]  shallow copy   realizar una copia 

course = ["Python", "Django","Flask", "Ruby", "MongoDB"]

new_list = course[0:3]

print(new_list)




print(course)
course_copy = course[::2]

print(course_copy)


# generar sublistas

course_copy = course[::-1]
print(course_copy)



# Metodo append    nos permite añadir un elemento a la lista


course.append("Ruby on Rails")
course.append("PHP")
course.append("Laravel")

print(course)
print(len(course))


#  Metodo insert  es mediante el indice y el elemento a añadir 

course.insert(0, "Rust")
course.insert(4, "C#")

print(course)
print(len(course))


# Metodo extend   ingresar mas elementos de un lista adicional 

#course = ["Python", "Django","Flask", "Ruby", "MongoDB"]
new_courses = ["React", "Next"]


course.extend(new_courses)
print(course)
print(len(course))



# Para buscar la palabra en el listado con   "in"


print(
    "Python" in  course
)

print(
    course.index("C#")
    )


# ELIMINAR ELEMENTOS


course.remove("Python")
print(course)
print(len(course))


course.pop()
print(course)
print(len(course))



# copy
# reverse
# sort


copy_list = course.copy()
print(copy_list)



#reverse

course.reverse()
print(course)


# sort ordenar de forma acendente 

course.sort()
print(course)