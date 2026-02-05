


# Analisis

### Variable de Entrada 
- n: Numero Base de 4 Cifras

### procesamiento 
- r1: Cuarto/Ultimo Dijito
- r2: Tercer Dijito 
- r3: Segundo dijito 
- r4: Primer Dijito 
- ni: Numero Inverso

r1=n%10
r2=(n//10)%10
r3=(n//100)%10
r4=(n//1000)%10

$ni=r4*1+r3*10+r3*10+r2*100+r1*1000$

## Diseño 

![diagrama de flujo ](diagrama.png )

## construccion

- codigo implementado en el archivo"Invierte_Number.py