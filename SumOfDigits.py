Student = ["Ashika","Prakalya"]
mark1 = [45,89]
mark2 = [67,87]

total = list(map(lambda a,b: a+b, mark1,mark2))
print(total)

result = list(map(lambda st,t:f"{st}:{t}",Student,total))

print(result)