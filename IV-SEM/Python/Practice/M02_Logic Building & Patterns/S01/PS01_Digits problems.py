n=int(input())
while n>0:
    digit=n%10
    if digit%2==0:
        print(digit,end=" ")
        n=n//10