def main():
    while True:
        n=int(input('type a number'))
        print(int_to_binary(n))

def int_to_binary(n):
    binary=''
    while n>1:
        digit=n%2
        n=n//2
        binary=digit+binary
    binary=str(n)+binary
    return binary
def x_to_2_to_k(x,k):
    ans=x
    for i in range(k):
        ans=ans*ans
    return ans
def x_raise_to_n(x,n):
    x_to_n=1
    binary=int_to_binary(n)
    for i in range(len(binary)):
        if binary[i]=='1':
            x_to_n=x_to_n*x_to_2_to_k(x,i)
    return x_to_n

if __name__=='__main__':
    main()