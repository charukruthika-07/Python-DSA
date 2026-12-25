num=int(input("Enter a number:"))
count=0
while num!=0:
    if num%2==0:
        num=num//12
        count=count+1
    else:
        num=num-1
        count=count+1
print("Number of steps to reduce num to zero=",count)

    


