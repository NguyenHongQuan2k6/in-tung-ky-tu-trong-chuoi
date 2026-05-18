# Bài 3: In từng ký tự trong chuỗi
# Viết chương trình:

# Nhập 1 chuỗi bất kỳ từ người dùng.

# In từng ký tự trong chuỗi, mỗi ký tự trên 1 dòng.

chuỗi = input("Nhập chuỗi: ")
for i in chuỗi:
    print(i)
for i in range(len(chuỗi)):
    print(f"Ký tư tại vị trí {i}: {chuỗi[i]}")