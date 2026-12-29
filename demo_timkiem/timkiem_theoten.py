samles = [
    {"id":"nv01","full_name":"Nguyễn Văn Hùng","department":"Kế toán"},
    {"id":"nv02","full_name":"Lê Thanh Hùng","department":"Marketing"},
    {"id":"nv03","full_name":"Trần Thị Lan","department":"Sản xuất"},
    {"id":"nv04","full_name":"Nguyễn Quốc Hùng","department":"Nhân sự"},
    {"id":"nv04","full_name":"Bùi Thanh Lan","department":"Nhân sự"},
    {"id":"nv04","full_name":"Ngô Thị Huyền","department":"Nhân sự"}
]

def binary_search(a, name, low, hight):
    if low <= hight:
        mid = (low + hight) // 2

        name = name.strip().lower()
        compare_name = a[mid]["full_name"].strip().lower()

        
        if name in compare_name:
            left, right = mid, mid
            while left >= 0 and name in a[left]["full_name"].strip().lower():
                left -= 1
            while right<len(a) and name in a[right]["full_name"].strip().lower():
                right += 1
            return left+1, right-1
        elif name > compare_name.split()[-1]:
            return binary_search(a,name,mid+1, hight)
        else:
            return binary_search(a,name,low,mid-1)
    return None,None

#Phải sắp xếp ds trước
samles.sort(key=lambda nv : nv["full_name"].split()[-1])
print("Danh sách sắp xếp theo họ tên: ")
for i in range(len(samles)):
    print(f"Mã nhân viên: {samles[i]["id"]} - Họ tên: {samles[i]["full_name"]} - Phòng ban: {samles[i]["department"]}")
print("\n")

name = "Hùng"
left,right = binary_search(samles, name, 0, len(samles)-1)

if left is not None:
    print(f"Tìm thấy nhân viên có tên {name} trong danh sách, danh sách tìm thấy: ")
    for i in range(left, right+1):
        print(f"Mã nhân viên: {samles[i]["id"]} - Họ tên: {samles[i]["full_name"]} - Phòng ban: {samles[i]["department"]}")
else:
    print(f"Không tìm thấy nhân viên có {name} trong danh sách")