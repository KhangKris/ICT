students = ["An", "Bình", "Chi", "Dũng", "Hà", "Khánh", "Linh", "Minh", "Ngọc", "Phúc"]
scores = [8.2, 7.5, 9.0, 6.8, 8.8, 7.0, 9.5, 8.0, 7.2, 8.6]
id_codes = ["10A-AN", "10A-BI", "10A-CH", "10A-DU", "10A-HA", "10A-KH", "10A-LI", "10A-MI", "10A-NG", "10A-PH"]

print("Dữ liệu ban đầu:")
print(f"Students: {students}")
print(f"Scores: {scores}")
print(f"ID Codes: {id_codes}\n")

# 1. Lấy 5 học sinh đầu tiên (tên, điểm, mã) thành 3 list mới.
first_5_students = students[:5]
first_5_scores = scores[:5]
first_5_id_codes = id_codes[:5]
print("1. 5 học sinh đầu tiên:")
print(f"   Tên: {first_5_students}")
print(f"   Điểm: {first_5_scores}")
print(f"   Mã: {first_5_id_codes}\n")

# 2. Lấy 4 học sinh cuối cùng (tên, điểm, mã).
last_4_students = students[-4:]
last_4_scores = scores[-4:]
last_4_id_codes = id_codes[-4:]
print("2. 4 học sinh cuối cùng:")
print(f"   Tên: {last_4_students}")
print(f"   Điểm: {last_4_scores}")
print(f"   Mã: {last_4_id_codes}\n")

# 3. Lấy các học sinh ở vị trí chỉ số chẵn (0, 2, 4, …) cho cả tên và điểm.
even_index_students = students[::2]
even_index_scores = scores[::2]
print("3. Học sinh ở vị trí chỉ số chẵn (tên và điểm):")
print(f"   Tên: {even_index_students}")
print(f"   Điểm: {even_index_scores}\n")

# 4. Lấy các học sinh ở vị trí chỉ số lẻ (1, 3, 5, …).
odd_index_students = students[1::2]
odd_index_scores = scores[1::2]
print("4. Học sinh ở vị trí chỉ số lẻ (tên và điểm):")
print(f"   Tên: {odd_index_students}")
print(f"   Điểm: {odd_index_scores}\n")

# 5. Đảo ngược thứ tự danh sách students bằng slicing.
reversed_students = students[::-1]
print("5. Danh sách students đảo ngược:")
print(f"   {reversed_students}\n")

# 6. Lấy 3 học sinh giữa danh sách (giữa của 10 là chỉ số 4, 5, 6 → Hà, Khánh, Linh).
# Đối với danh sách có 10 phần tử, 3 học sinh ở giữa sẽ là các phần tử tại chỉ số 4, 5, 6.
middle_3_students = students[4:7]
middle_3_scores = scores[4:7]
middle_3_id_codes = id_codes[4:7]
print("6. 3 học sinh giữa danh sách (chỉ số 4, 5, 6):")
print(f"   Tên: {middle_3_students}")
print(f"   Điểm: {middle_3_scores}")
print(f"   Mã: {middle_3_id_codes}\n")

# 7. Tạo danh sách top 3 điểm đầu tiên từ scores nhưng theo thứ tự ngược (dùng chỉ step âm).
# "Top 3 điểm đầu tiên" được hiểu là 3 phần tử đầu tiên của danh sách scores.
# Sau đó đảo ngược thứ tự của 3 phần tử này.
first_3_scores_reversed = scores[2::-1]
print("7. Top 3 điểm đầu tiên từ scores theo thứ tự ngược:")
print(f"   {first_3_scores_reversed}\n")
