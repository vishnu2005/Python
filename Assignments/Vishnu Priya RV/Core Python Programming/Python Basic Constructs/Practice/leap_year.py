yr=int(input("enter year:"))
if(yr>0000 & yr<=9999):
    if((yr%400==0) or (yr%100!=0 and yr%4==0)):
        print("Leap year")
    else:
        print("NOT a Leap Year")
else:
    print("Enter a valid year!!")