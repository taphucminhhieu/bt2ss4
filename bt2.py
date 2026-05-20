total_week = 0
average_week = 0
count_day = 0
for day in range(1,8):
    day_lance = int(input(f"Nhập doanh thu từng ngày {day} : "))
    total_week = total_week + day_lance

    if day_lance >= 5000000 :
        count_day = count_day + 1


print ("---BÁO CÁO DOANH THU TUẦN RIKKEI STORE---")
# tổng doanh thu cả tuần
print (f"Tổng doanh thu cả tuần : {total_week}vnd")
# doanh thu trung bình mỗi ngày
average_week = total_week / 7 
print (f"doanh thu trung bình mỗi ngày: {average_week}vnd")
# đêm doanh thu > 5,000,000  VNĐ
print(f"số ngày đạt doanh thu  mục tiêu (>= 5000000 vnd): {count_day}ngày")