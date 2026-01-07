def main():
  while True:
    n=int(input('whats the number'))
    if isprime(n):
      print("prime")
    else :
      print("composite")    
def isprime(n):
    p=2
    if n<=1:
      return False
    else:
       while p<n:
          if n%p == 0 :
             return False
          else:
             p+=1
    return True
if __name__=="__main__":
  main()