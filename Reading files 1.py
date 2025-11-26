open_file = open("practice.txt", "r")
print(open_file.writable())
print(open_file.readable())
print(open_file.read())


print(open_file.read(5))  # counting every single characters.
open_file.close()

# Example 2

prac2 = open("prac 2.txt", "r")
for members in prac2.readlines():
    print(members)
print(prac2.readlines(2))

prac2.close()
