n=int(input('Enter a number:'))
for k in range(1,150):
    if k%2==0 and k%n==0:
        print('Smallest Even Multiple=',k)
        break