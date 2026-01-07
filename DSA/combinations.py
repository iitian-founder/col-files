def main():
   while True:
      n=int(input('type n to find ncr'))
      r= int(input('type r to find ncr'))
      output=nCr(n,r)
      print(f'{n}C{r}={output}')

def factorial(n):
    if n==0:
        return 1
    elif n<0 :
        return 'error' 
    else:
     value=1
     for i in range (1,n+1):
        value*=i
     return value
def nCr(n,r):
   return factorial(n)/(factorial(r)*factorial(n-r))
if __name__=='__main__':
   main()