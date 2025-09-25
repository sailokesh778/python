#7.write a programe that takes the user weight and calculate their 
#  weight(BMI). then categorize their BMI has
#I. under weight ----> belowe 50
#II.normal weight----> 50 to 80
#III.over weight ----> 80 and above 


weight = float(input("Enter your weight in kg:"))
height = float(input("Enter your height in meters:))

BMI=weight / (height * height)  # calculate BMI

print(F"your BMI is:{BMI:.2f}")

if BMI < 50:                         # categorize BMI 
    print("category: under weight")
elif 50 <= BMI < 80:
    print("category: normal weight")
else:
    print("category: over weight")
age = int(input("enter age"))
if age >= 18:
    print("eligible to vote")
else:
    print("not eligible to vote")       