'''
Phan tich loi:

- transaction.strip() khong thay doi truc tiep chuoi goc
vi chuoi trong Python la immutable.

- Chuoi giao dich dang duoc ngan cach boi dau |

- transaction.split("-") la sai
vi dau - chi nam trong ma khoa hoc PYTHON-01
khong phai dau tach du lieu.

- Khi split("-")
du lieu se bi tach sai:
PYTHON-01 thanh PYTHON va 01
lam cac vi tri trong parts bi lech.

- Sau khi split("|")
can strip() tung phan
de xoa khoang trang du thua.

- amount dang la chuoi
nen can doi sang int
roi moi format duoc dau phay ngan cach hang nghin.
'''

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()

course_code = parts[1].strip()

amount = int(parts[2].strip())

status = parts[3].strip().upper()

print("Hoc vien:", student_name)

print("Khoa hoc:", course_code)

print("So tien:", f"{amount:,}", "VND")

print("Trang thai:", status)