d = open("file.txt","r")
print(d.read())

e = open("file.txt","w")
e.write("How are you?")

f = open("file.txt","a")
f.write("\nI am fine.")

with open("file.txt","a") as g:
    g.write("File handle")

print(f.close())



