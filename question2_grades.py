filename = "grades.txt"

# الف) ایجاد فایل و ذخیره نام و نمره
students = [
    "Ali:18\n",
    "Sara:19.5\n",
    "Reza:15\n",
    "Maryam:17\n",
]

try:
    with open(filename, "w", encoding="utf-8") as file:
        file.writelines(students)

    # ب) خواندن فایل و نمایش نام‌ها
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    print("نام دانشجویان:")
    for line in lines:
        name = line.strip().split(":")[0]
        print(name)

# ج) مدیریت خطاها
except FileNotFoundError:
    print("خطا: فایل پیدا نشد.")
except PermissionError:
    print("خطا: اجازه دسترسی به فایل وجود ندارد.")
except UnicodeDecodeError:
    print("خطا: کدگذاری فایل قابل خواندن نیست.")
except OSError as error:
    print("خطا در کار با فایل:", error)
