from lxml import etree
tree = etree.parse('sv.xml')
root = tree.getroot()
#1
print("1. Lấy tất cả các sinh viên")
students = root.xpath("//student")
for s in students:
    print(f"id: {s.find('id').text}, Tên: {s.find('name').text}, Ngày sinh: {s.find('date').text}")

#2
print("\n2.Ten tat ca sinh vien")
sv= root.xpath("//student/name/text()")
print(sv)

#3
print("\n3.Lay tat ca id sinh vien")
idsv = root.xpath("//student/id/text()")
print(idsv)

#4
print("\n4.Lấy ngày sinh của sinh viên có id = SV01")
sv01 = root.xpath("/school/student[id='SV01']/date/text()")
print(sv01)

#5
print("\n5. Lấy các khóa học")  
kh = root.xpath("//course/text()")
print(kh)

#6
print("\n6.Lấy toàn bộ thông tin của sinh viên đầu tiên")
tt = root.xpath("student[1]")[0]
print(f"id:{tt.find('id').text}, ten:{tt.find('name').text}, ngay sinh:{tt.find('date').text}")

#7
print("\n7. Mã sinh viên học Vatly203:")
msv= root.xpath("//enrollment[course='Vatly203']/studentRef/text()")
print(msv)

# 8. Tên sinh viên học Toan101
print("\n8. Tên sinh viên học Toan101:")
tsvT= root.xpath("//student[id=//enrollment[course='Toan101']/studentRef]/name/text()")
print(tsvT)

# 9. Tên sinh viên học Vatly203
print("\n9. Tên sinh viên học Vatly203:")
tsvL= root.xpath("//student[id=//enrollment[course='Vatly203']/studentRef]/name/text()")
print(tsvL)

# 10. Ngày sinh SV01 
print("\n10. Ngày sinh SV01:")
print(root.xpath("//student[id='SV01']/date/text()")[0])

# 11. Tên và ngày sinh sinh viên sinh năm 1997
print("\n11. Sinh viên sinh năm 1997:")
for s in root.xpath("//student[contains(date,'1997')]"):
    print(f"{s.find('name').text} - {s.find('date').text}")

# 12. Tên sinh viên có ngày sinh trước 1998
print("\n12. Sinh viên sinh trước năm 1998:")
for s in root.xpath("//student[number(substring(date,1,4)) < 1998]"):
    print("-", s.find('name').text)

# 13. Đếm tổng số sinh viên
print("\n13. Tổng số sinh viên:", int(root.xpath("count(//student)")))

# 14. Sinh viên chưa đăng ký môn nào
print("\n14. Sinh viên chưa đăng ký môn nào:")
for name in root.xpath("//student[not(id=//enrollment/studentRef)]/name/text()"):
    print("-", name)

# 15. <date> anh em ngay sau <name> của SV01
print("\n15. <date> ngay sau <name> của SV01:")
print(root.xpath("//student[id='SV01']/name/following-sibling::date/text()")[0])

# 16. <id> anh em ngay trước <name> của SV02
print("\n16. <id> ngay trước <name> của SV02:")
print(root.xpath("//student[id='SV02']/name/preceding-sibling::id/text()")[0])

# 17. Tất cả <course> trong enrollment của SV03
print("\n17. <course> trong enrollment của SV03:")
for c in root.xpath("//enrollment[studentRef='SV03']/course/text()"):
    print("-", c)

# 18. Sinh viên có họ 'Trần'
print("\n18. Sinh viên họ Trần:")
for name in root.xpath("//student[starts-with(name,'Trần')]/name/text()"):
    print("-", name)

# 19. Năm sinh của SV01
print("\n19. Năm sinh của SV01:")
print(root.xpath("substring(//student[id='SV01']/date/text(),1,4)"))