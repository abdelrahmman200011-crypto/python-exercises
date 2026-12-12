print("=======================================")
print("      🎓 SMART STUDENT DASHBOARD 🎓    ")
print("=======================================")

institute = ("Computer Technology Institute", "Tanta", 2026)

student_info = {
    "name": "Abdulrahman Tamer",
    "age": 18,
    "track": "Programming"  
}

# قائمة المواد والتقيمات (List)
materials = ["Programming", "Web Development",  "Cyber Security", "English", "Graphic Design", "Interior Design", ["Good", "Very Good", "Excellent"]]


print(" Institute         :", institute) 
print(" Student Name      :", student_info.get("name"))
print(" Track             :", student_info.get("track")) 

print(" First Term Grade  : " + materials[6][2]) 

print("---------------------------------------")
print("      ***COURSES (First Term)***      ")
print("---------------------------------------")

# حساب عدد المواد (نطرح 1 لاستبعاد قائمة التقيمات)
print("Total recorded materials :", len(materials) - 1)

#  حذف قائمة التقديرات قبل الترتيب (عشان نرتب أسماء المواد بس)
materials.remove(["Good", "Very Good", "Excellent"])

materials.append("pyhon")

materials.sort()
print("Updated materials (Sorted A-Z):")
print(materials)

materials.sort(reverse=True)

print("Updated materials (Sorted Z-A):")    
print(materials)

print("=======================================")
