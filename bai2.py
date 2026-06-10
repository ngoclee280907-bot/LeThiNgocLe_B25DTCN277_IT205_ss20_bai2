# PHÂN TÍCH LỖI
# 1. SofM chỉ có 2 phần tử: ("SofM", 150)
# Khi truy cập p[2] sẽ vượt quá phạm vi tuple
# IndexError: tuple index out of range

# 2. Nếu sửa SofM thành ("SofM", 150, 2800),
# chương trình sẽ lỗi ở Optimus tại dòng int(r)
# Vì int("N/A") không hợp lệ => ValueError

# 3. print("Đang xử lý:", p) giúp biết chương trình
# đang xử lý bản ghi nào trước khi bị lỗi (Debug)

# 4. Các biến ds, p, t, m, r, b quá ngắn và khó hiểu
# nên đổi tên biến: 
# ds thành player_records
# p thành record
# t thành name
# m thành matches
# r thành mmr
# b thành bonus

# SỬA LỖI
data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

print("--- BẢNG TÍNH THƯỞNG RP ---")

for record in data:
    name = record[0]

    try:
        matches = record[1]
        mmr = int(record[2])

        bonus = calculate_bonus(matches, mmr)

        print(f"Tuyển thủ {name} nhận được {bonus} RP")

    except IndexError:
        print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
        continue

    except ValueError:
        print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
        continue

print("--- HOÀN TẤT ---")