import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id.strip().upper()
        self.name = name.strip().title()

        def display_info(self):
            class_name = self.__class__.__name__
            role_mapping = {
                "FullTimeEmployee": "Full-time",
                "PartTimeEmployee": "Part-time",
                "InternEmployee": "Intern"
            }

            role = role_mapping.get(class_name, "Employee")
            print(f"Mã NV: {self.employee_id} | Họ tên: {self.name:<15} | Loại: {role}")

        @abstractmethod
        def calculate_salary(self):
            pass

class FullTimeEmployee(Employee):
    # nv toàn thời gian
    def __int__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus
        
    def calculate_salary(self):
        # lươg
        return self.base_salary + self.bonus
    
class PartTimeEmployee(Employee):
    # nv bán thời gian
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate
    
class InternEmployee(Employee):
    # tts
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance
    
    def calculate_salary(self):
        return self.allowance
    

def display_employees(employees_list):
    print("DANH SÁCH NHÂN VIÊN")
    if not employees_list:
        print("Hệ thống hiện tại chưa có nhân viên nào")
        return
    for emp in employees_list:
        emp.display_info()

def display_salaries(employees_list: list[Employee]) -> None:
    print("BẢNG LƯƠNG NHÂN VIÊN")
    if not employees_list:
        print("Hệ thống trống, không thể xuất bảng lương")
        return
    for emp in employees_list:
        salary = emp.calculate_salary()
        print(f"{emp.employee_id} | {emp.name} | Lương: {salary} VND")

def run_salary_manager():
    employees = [
        FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
        PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
        InternEmployee("E003", "Le Van C", 3000000)
    ]

    while True:
        print("""=== EMPLOYEE SALARY MANAGER ===
                1. Xem danh sách nhân viên
                2. Tính lương toàn bộ nhân viên
                3. Thoát chương trình
                ================================
                Chọn chức năng (1-3):
        """)
        
        choice = input("Chọn chức năng (1-3): ").strip()

        match choice:
            case "1":
                display_employees(employees)
            case "2":
                display_salaries(employees)
            case "3":
                print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng thử lại")


if __name__ == "__main__":
    run_salary_manager()