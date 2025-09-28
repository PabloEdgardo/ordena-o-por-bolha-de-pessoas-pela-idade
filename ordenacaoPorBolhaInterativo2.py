lst=[]
swap=True
count = 0
num = int(input("digite o numero de pessoas para serem organizadas por idade: "))

for i in range(num):
        print("digite nome da pessoa ",i + 1,": ", sep="", end="")
        nome = input()
        idade = int(input("digite idade: "))
        pessoa = [nome, idade]
        lst.append(pessoa)
print("i :",lst,"\n")

while swap:
    swap = False
    for i in range(len(lst) - 1):
        if lst[i][1] > lst[i + 1][1]:
            swap = True
            lst[i], lst[i + 1] = lst[i+1],lst[i]
            count +=1
            print(count,":",lst)
print("\nsort", end=": ")
for i in range(len(lst)):
     print(lst[i][0]," : ",lst[i][1], sep="",end=" ")

input()
print("end")