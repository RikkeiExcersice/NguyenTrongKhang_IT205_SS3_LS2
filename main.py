total_budget = 0

for i in range(3):
    salary = int(input(f"Nhập lương nhân viên {i+1} (VNĐ): "))
    total_budget += salary

print(f"Tổng ngân sách = {total_budget:,} VNĐ")
