name=input("Full name: ")
email=input(" Email: ")
number=input("Mobile : ")
age= int(input("Age: "))
a=name.count(" ")
b=email.count("@")
c=email.count(".")
n=len(name)
m=len(number)
if  a>=1 and name[0]!= " " and name[n-1]!=" " :
    if b>=1 and c>=1 and email[0]!="@" :
        if m==10 and number.isdigit()==True and number[0]!=0 :
            if age >= 18 and age <= 60:
                print("user profile is valid")
            else :
                 print("user profile is invalid")

         else :
             print("user profile is invalid")
    else :
        print("user profile is invalid")
else :
    print("user profile is invalid")
                 







