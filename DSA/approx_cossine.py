from combinations import factorial
import math
def main():
    while True:
        x=float(input('whats x'))
        cos_x=approx_cosine(degree_to_radian(x))
        print(cos_x)
def approx_cosine(x,n=10):
    value=0
    for  i in range(0,n+1):
        value+=((-1)**i)*(x**(2*i))/factorial(2*i)
    return value
def degree_to_radian(angle):
    return angle*math.pi/180
if __name__=='__main__':
    main()