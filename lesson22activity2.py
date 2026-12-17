def factors(num):
    print("The Factors of ",num,"are:")
    for i in range(1,num+1):
        if num%i==0:
            print(i)
num = int(input("Enter A Number"))
factors(num)