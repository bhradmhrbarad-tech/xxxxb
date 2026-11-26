x=input("enter name: ")
print(x)
n1=x.lstrip()# عقبی رو حذف میکنه
n2=x.rstrip()# جلویی رو حذف میکنند
n3=x.strip()# هم جلو و هم عقب را حذف میکند
print(n1,n2,n3)