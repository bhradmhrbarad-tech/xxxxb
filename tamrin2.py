w=0
n1=[]
tedad=int(input("tedad bede: "))
for t in range(tedad):
    w=w+1
    n1.append(int(input(f"namber({w}/{tedad}): ")))
print(f"avg={(sum(n1))/tedad}")

