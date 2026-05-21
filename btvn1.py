# lí do cách duyệt khiến báo cáo không gom dữ liệu theo từng chi nhánh: sai thứ tự vòng lặp
# do cơ chế của nested loop và đề bài yêu cầu duyệt từng chi nhánh trong mỗi chi nhánh duyệt từng tháng nên việc đảo thứ tự vòng lặp cho nhau là hợp lí
# Vòng lặp trong nên duyệt theo tháng để đúng yêu cầu đề bài


branch_count = int(input( "Nhập sỏ lượng chi nhánh: "))
month_count = 3

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, thang {month}: ")
        )
        
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đông")