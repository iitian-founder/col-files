def main():
    while True:
      x=float(input('whats X'))
      error=float(input('whats the error you want in cube root'))
      cube_root_approx=compute_cube_root_bianary(x,error)
      print(f"The cube root of {x} with the maximum error of {error} is {cube_root_approx}")
def compute_cube_root_linear(x,err):
    
    if x>1:
        value=0
        while value**3<x:
         value+=err
        return value-err/2
    else:
       value=x
       while value**3<x:
          value+=err
       return value -err/2
def compute_cube_root_bianary(x,err):
   lo=min(1,x)
   hi=max(1,x)
   while lo<hi:
      mid=(lo+hi)/2
      if (mid+err)**3<x:
         lo=mid+err
      elif (mid-err)**3>x:
         hi=mid-err
      else:
         return mid
if __name__=="__main__":
   main()
    

       