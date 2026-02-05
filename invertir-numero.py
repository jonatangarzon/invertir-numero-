# programa para invertir un munero de 4 dijitos 

# input 
n = input("dijite un numero de 4 dijitos: ")
n = int(n)

# processing 
r4 = n%10 
r3 =(n//10)%10
r2 =(n//100)%10
r1 =(n//1000)%10

ni = r4*1000 + r3*100 + r2*10 + r1
# output 
print("------resultados----")
print("numero original: " + str(n))
print("ultimo digito: " + str(r4))
print("tercer dijito: " + str(r3))
print("segundo dijito: " + str(r2))
print("primer dijito: " + str (r1))
n1=r4*1+r3*10+r2*100+r1*1000