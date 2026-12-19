#i = 0
#while i <= 4:
    #print("meow")
    #i += 1
#for _ in range(3):
   # print("woof")
# while True:
#     n = int(input("What's n? "))
#     if n > 0:
#         break

# for _ in range(n):
#     print("meow")   

# students = ["Hermione", "Harry", "Ron"]

# for i in range(len(students)):
#     print(i, students[i])

# students = {"Hermione" : "Gryffindor",
#  "Harry" : "Gryffindor",
#   "Ron" : "Gryffindor",
#   "Draco" : "Slytherin",
#   }

# for i in students:
#     print(i, students[i], sep = ", ")


def main():
    var = int(input("Size of square: "))
    print_square(var)

def print_square(size):
    for i in range(size): #rows
        for j in range(size): #how many in each row
            print("#", end ="") #print brick
        print() 

main()
    