year=int(input("Enter the Year:"))     #without using function

if year%400==0 and year%100==0:
    print(year,"is leap year")
elif year%4==0 and year%100!=0:
    print(year,"is leap year")
else:
    print(year,"is not leap year")



def leapyear(year):                     #using function
    if (year%4==0):
        if (year%400==0) and (year%100!=0):
            return f"{year} is aleap year" 
    return f"{year} is not a leap year"
    

year=int(input("Enter the year:"))
print(leapyear(year))