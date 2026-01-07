
def gcd(a,b):
    if a>b:
        a,b=b,a
    for i in range(a,0,-1):
        if a%i==0 and b%i==0:
            return i
def main():
    while True:
     a=int(input('a'))
     b=int(input('b'))
     print('gcd is',gcd(a,b))

if __name__=='__main__':
    main()
    
    