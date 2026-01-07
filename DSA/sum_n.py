a=int(input('whats a'))
b=int(input('whats b'))
n=1
gcd=1
while n <=b and n<=a:
    if  a%n==0 and b%n==0:
        gcd=n
    n=n+1
print(gcd)