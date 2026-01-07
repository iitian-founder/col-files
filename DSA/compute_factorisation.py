import math
def main():
  n=int(input("what is the number"))
  prime_factors=factorise(n)
  display_factors(prime_factors,n)
  #print(prime_factors)
  multiplied_number=1
  for factor in prime_factors:
     multiplied_number=multiplied_number*factor
  print(multiplied_number)
     
def isprime(n):
    p=2
    if n<=1:
      return False
    else:
       while p*p<=n:
          if n%p == 0 :
             return False
          else:
             p+=1
    return True
def factorise(f):
   k=1
   prime_factors=[]
   while k<=f:
     if isprime(k) and f%k==0:
       prime_factors.append(k)
       f=f/k
     else:
        k+=1
   return prime_factors
def display_factors(prime_factors,number):
   print(f"{number}=" ,end="")
   i=0
   while i<len(prime_factors)-1:
      print(f"{prime_factors[i]}", end="x")
      i+=1
   if len(prime_factors)!=0:
     print(f"{prime_factors[i]}")
   else:
      print(number)
if __name__=='__main__':
   main()
   