# نظام إدارة المرور البسيط

# قائمة لتخزين معلومات السيارات
traffic_registry = []

# دالة لإضافة سيارة
def add_car():
    plate = input("أدخل رقم اللوحة: ")
    color = input("أدخل لون السيارة: ")
    status = input("أدخل حالة المرور (مسموح/متوقف): ")
    car = {"plate": plate, "color": color, "status": status}
    traffic_registry.append(car)
    print("تمت إضافة السيارة بنجاح!\n")

# دالة لعرض جميع السيارات
def show_cars():
    if not traffic_registry:
        print("لا توجد سيارات في النظام.\n")
        return
    print("قائمة السيارات:")
    for i, car in enumerate(traffic_registry, 1):
        print(f"{i}. اللوحة: {car['plate']}, اللون: {car['color']}, الحالة: {car['status']}")
    print()

# دالة لتحديث حالة المرور لسيارة
def update_status():
    plate = input("أدخل رقم لوحة السيارة لتحديث الحالة: ")
    for car in traffic_registry:
        if car["plate"] == plate:
            new_status = input("أدخل الحالة الجديدة (مسموح/متوقف): ")
            car["status"] = new_status
            print("تم تحديث الحالة بنجاح!\n")
            return
    print("لم يتم العثور على السيارة.\n")

# دالة لحذف سيارة
def delete_car():
    plate = input("أدخل رقم لوحة السيارة للحذف: ")
    for car in traffic_registry:
        if car["plate"] == plate:
            traffic_registry.remove(car)
            print("تم حذف السيارة بنجاح!\n")
            return
    print("لم يتم العثور على السيارة.\n")

# القائمة الرئيسية
def main_menu():
    while True:
        print("=== نظام إدارة المرور ===")
        print("1. إضافة سيارة")
        print("2. عرض السيارات")
        print("3. تحديث حالة المرور")
        print("4. حذف سيارة")
        print("5. خروج")

        choice = input("اختر رقم العملية: ")
        if choice == "1":
            add_car()
        elif choice == "2":
            show_cars()
        elif choice == "3":
            update_status()
        elif choice == "4":
            delete_car()
        elif choice == "5":
            print("وداعاً!")
            break
        else:
            print("خيار غير صحيح، حاول مرة أخرى.\n")

# تشغيل البرنامج
if __name__ == "__main__":
    main_menu()
