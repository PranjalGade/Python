def func():
    try:
        L=[1,2,3,4,5]
        i=int(input("Enter the index:"))
        print(L[i])
        return 1
    except:
        print("Some error occured")
        return 0
    finally:
        print("Iam always executed")
x=func()
print(x)

