#Q. WAP to check whether the given number is prime or not

#1st method by using counter
num=120
count =0
for i in range(1,num+1):
    if num%i==0:
        print(i)
        count = count+1
if count==2:
    print(num,"is a prime number")
else:
    print(num,"is not a prime number")

#2nd method by keeping counter=0 we can reduce 2 iterations
num=110
count=0
for i in range(2,num):
    if num%i==0:
        count += 1
if count==0:
    print(num,"is a prime number")
else:
    print(num,"is not a prime number")

#3rd method we can reduce the iterations to half
num=22
count=0
if num>1:
    for i in range(2,num//2+1):
        if num%i==0:
            count += 1
if count==0:
    print(num,"is a prime number..")
else:
    print(num,"is not a prime number..")

#4th method by using break method
num=11
if num>1:
    for i in range(2,num):
        if num%i==0:
            print(num,"is not a prime number..")
            break
    else:
        print(num,"is a prime number..")




