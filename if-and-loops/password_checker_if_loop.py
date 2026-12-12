password= "python123"
user_password=input("Enter your password: ")

if user_password == password:
    print("Logged in successfully.")
else : 
    print("Incorrect password. Please try again.")   

# تم استخدام حلقة for للسماح للمستخدم بمحاولة إدخال كلمة المرور مرتين قبل تعليق الحساب.
#  إذا كانت كلمة المرور صحيحة، يتم تسجيل الدخول بنجاح. 
# إذا كانت كلمة المرور غير صحيحة بعد محاولتين، يتم تعليق الحساب.
    for x in range(2):
        user_password=input("Enter your password: ")
        if user_password == password:
            print("Logged in successfully.")
            break
        else:
            print("Incorrect password. Please try again.")

print("Your account has been suspended because you do not know the password.")