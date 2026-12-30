class Car:
    # الف) سازنده
    def __init__(self, brand, model, year, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage
        self.service_history = []  # در ابتدا خالی

    # ب) ثبت سرویس
    def add_service(self, km):
        if not self.service_history or km > self.service_history[-1]:
            self.service_history.append(km)
        else:
            print(f"خطا: کیلومتر {km} باید بیشتر از آخرین سرویس "
                  f"({self.service_history[-1]}) باشد.")

    # ج) آیا خودرو به سرویس نیاز دارد؟
    def needs_service(self):
        if not self.service_history:
            return True
        return self.mileage - self.service_history[-1] > 10000

    # د) نمایش خوانا
    def __str__(self):
        return (f"برند: {self.brand} | مدل: {self.model} | "
                f"سال ساخت: {self.year} | کیلومتر فعلی: {self.mileage}")

    # هـ) برابری بر اساس برند و مدل
    def __eq__(self, other):
        if not isinstance(other, Car):
            return NotImplemented
        return self.brand == other.brand and self.model == other.model


# و) آزمایش کلاس
car1 = Car("Toyota", "Corolla", 2018, 85000)
car2 = Car("Hyundai", "Elantra", 2020, 42000)

car1.add_service(60000)
car1.add_service(70000)

car2.add_service(20000)
car2.add_service(35000)

print(car1)
print(car2)
print("آیا دو خودرو برابرند؟", car1 == car2)
print("خودرو اول به سرویس نیاز دارد؟", car1.needs_service())
print("خودرو دوم به سرویس نیاز دارد؟", car2.needs_service())
