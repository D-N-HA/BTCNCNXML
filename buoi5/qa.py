from lxml import etree


tree = etree.parse('quanan.xml')
root = tree.getroot()



# 1. Lấy tất cả bàn
print("\n1. Lấy tất cả bàn")
ds = root.xpath("//BAN")
for s in ds:
    print(f"soban:{s.find('SOBAN').text}, tenban:{s.find('TENBAN').text}")

# 2. Lấy tất cả nhân viên
print("\n2. Lấy tất cả nhân viên")
dsnv =root.xpath("//NHANVIEN")
for s in dsnv:
    data={child.tag: child.text for child in s}
    print(",".join([f"{k}: {v}"for k,v in data.items()]))
    


# 3. Lấy tất cả tên món
print("\n3. Lấy tất cả tên món")
result = root.xpath("//MON/TENMON/text()")
print(result)

# 4. Lấy tên nhân viên có mã NV02
print("\n4. Lấy tên nhân viên có mã NV02")
result = root.xpath("//NHANVIEN[MANV='NV02']/TENV/text()")
print(result)

# 5. Lấy tên và số điện thoại của nhân viên NV03
print("\n5. Lấy tên và số điện thoại của nhân viên NV03")
result = root.xpath("//NHANVIEN[MANV='NV03']/TENV/text() | //NHANVIEN[MANV='NV03']/SDT/text()")
print(result)

# 6. Lấy tên món có giá > 50,000
print("\n6. Lấy tên món có giá > 50000")
result = root.xpath("//MON[GIA>50000]/TENMON/text()")
print(result)

# 7. Lấy số bàn của hóa đơn HD03
print("\n7. Lấy số bàn của hóa đơn HD03")
result = root.xpath("//HOADON[SOHD='HD03']/SOBAN/text()")
print(result)

# 8. Lấy tên món có mã M02
print("\n8. Lấy tên món có mã M02")
result = root.xpath("//MON[MAMON='M02']/TENMON/text()")
print(result)

# 9. Lấy ngày lập của hóa đơn HD03
print("\n9. Lấy ngày lập của hóa đơn HD03")
result = root.xpath("//HOADON[SOHD='HD03']/NGAYLAP/text()")
print(result)

# 10. Lấy tất cả mã món trong hóa đơn HD01
print("\n10. Lấy tất cả mã món trong hóa đơn HD01")
result = root.xpath("//HOADON[SOHD='HD01']/CTHDS/CTHD/MAMON/text()")
print(result)

# 11. Lấy tên món trong hóa đơn HD01
print("\n11. Lấy tên món trong hóa đơn HD01")
result = root.xpath("//MON[MAMON=//HOADON[SOHD='HD01']/CTHDS/CTHD/MAMON]/TENMON/text()")
print(result)

# 12. Lấy tên nhân viên lập hóa đơn HD02
print("\n12. Lấy tên nhân viên lập hóa đơn HD02")
result = root.xpath("//NHANVIEN[MANV=//HOADON[SOHD='HD02']/MANV]/TENV/text()")
print(result)

# 13. Đếm số bàn
print("\n13. Đếm số bàn")
result = root.xpath("count(//BAN)")
print(result)

# 14. Đếm số hóa đơn lập bởi NV01
print("\n14. Đếm số hóa đơn lập bởi NV01")
result = root.xpath("count(//HOADON[MANV='NV01'])")
print(result)

# 15. Lấy tên tất cả món có trong hóa đơn của bàn số 2
print("\n15. Lấy tên tất cả món có trong hóa đơn của bàn số 2")
result = root.xpath("//MON[MAMON=//HOADON[SOBAN=2]/CTHDS/CTHD/MAMON]/TENMON/text()")
print(result)

# 16. Lấy tất cả nhân viên từng lập hóa đơn cho bàn số 3
print("\n16. Lấy tất cả nhân viên từng lập hóa đơn cho bàn số 3")
result = root.xpath("//NHANVIEN[MANV=//HOADON[SOBAN=3]/MANV]")
print(result)

# 17. Lấy tất cả hóa đơn mà nhân viên nữ lập
print("\n17. Lấy tất cả hóa đơn mà nhân viên nữ lập")
result = root.xpath("//HOADON[MANV=//NHANVIEN[GIOITINH='Nữ']/MANV]")
for hd in result:
    data = {child.tag: child.text for child in hd}
    print(", ".join([f"{k}: {v}" for k, v in data.items()]))

# 18. Lấy tất cả nhân viên từng phục vụ bàn số 1
print("\n18. Lấy tất cả nhân viên từng phục vụ bàn số 1")
result = root.xpath("//NHANVIEN[MANV=//HOADON[SOBAN=1]/MANV]")
for hd in result:
    data = {child.tag: child.text for child in hd}
    print(", ".join([f"{k}: {v}" for k, v in data.items()]))

print("\n19. Món được gọi >1 lần:")
result = root.xpath("//MON[count(//CTHD[MAMON=current()/MAMON])>1]")
for m in result:
    print(m.findtext("TENMON"))


# 20. Lấy tên bàn + ngày lập hóa đơn tương ứng SOHD='HD02'
print("\n20. Lấy tên bàn + ngày lập hóa đơn tương ứng SOHD='HD02'")
result = root.xpath("//BAN[SOBAN=//HOADON[SOHD='HD02']/SOBAN]/TENBAN/text() | //HOADON[SOHD='HD02']/NGAYLAP/text()")
print(result)