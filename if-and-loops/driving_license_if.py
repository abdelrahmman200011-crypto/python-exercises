user_number=int(input ("Enter a number: ")) 

if user_number >= 18 :
    print ("Eligible for driving license")
else:
    z= 18 - user_number
    print ("Not Eligible for driving license, wait for", z, "years")
