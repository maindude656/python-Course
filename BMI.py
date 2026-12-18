
class BMI:
    def __init__(self, name, weight, height):
        self.name = name
        self.weight = weight
        self.height = height

    # محاسبه شاخص توده بدنی
    def calculate_bmi(self):
        return self.weight / (self.height ** 2)

    # تعیین وضعیت بدن
    def get_status(self):
        bmi = self.calculate_bmi()

        if bmi < 18.5:
            return "کمبود وزن"
        elif bmi < 25:
            return "وزن طبیعی"
        elif bmi < 30:
            return "اضافه وزن"
        else:
            return "چاقی"

    # نمایش اطلاعات
    def show_info(self):
        print("----------------------")
        print("نام:", self.name)
        print("وزن:", self.weight, "کیلوگرم")
        print("قد:", self.height, "متر")
        print("BMI:", round(self.calculate_bmi(), 2))
        print("وضعیت:", self.get_status())
        print("----------------------")


# دریافت اطلاعات از کاربر
name = input("نام خود را وارد کنید: ")
weight = float(input("وزن خود را به کیلوگرم وارد کنید: "))
height = float(input("قد خود را به متر وارد کنید: "))

# ساخت شیء از کلاس BMI
person = BMI(name, weight, height)

# نمایش نتیجه
person.show_info()
