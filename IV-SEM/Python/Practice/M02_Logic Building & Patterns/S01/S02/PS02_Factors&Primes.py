'''Print all the factors of the given number
input : 12
output : 1 2 3 4 6 12 '''
n=int(input("Enter a number: "))
for i in range(1,n+1):
    if n%i==0:
        print(i,end=" ")
print(n)

'''Print all the factors of the given number
input : 12
output : 6 '''

n=int(input("Enter a number: "))
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
print(count)


'''check whether the given number is prime or not
input : 11
output : prime 

input : 9
output : not prime'''
9
n=int(input("Enter a number: "))
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
if count==2:
    print("prime")
else:    
    print("not prime")

'''Print all the prime numbers in the given range

input : 1 10
output : 2 5 7'''

lower=int(input("Enter lower limit: "))
upper=int(input("Enter upper limit: "))
for i in range(lower,upper+1):
    count=0
    for j in range(1,i+1):
        if i%j==0:
            count+=1
    if count==2:
        print(i,end=" ")

        