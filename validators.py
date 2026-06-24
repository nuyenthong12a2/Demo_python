
class VehicleValidationError(Exception):
    """Validate trong hệ thống"""
    pass

class EmptyInputError(VehicleValidationError):
    """Lỗi khi người dùng để trống thông tin"""
    def __init__(self, field_name):
        self.message = f"Lỗi: {field_name} không được để trống!"
        super().__init__(self.message)

class NegativeNumberError(VehicleValidationError):
    """Lỗi khi người dùng nhập số âm"""
    def __init__(self, field_name):
        self.message = f"Lỗi: {field_name} phải lớn hơn hoặc bằng 0 không được âm!"
        super().__init__(self.message)

class InvalidNumberError(VehicleValidationError):
    """Lỗi khi nhập sai kiểu dữ liệu (nhập chữ vào ô số)"""
    def __init__(self):
        self.message = "Lỗi: Kiểu dữ liệu phải là số hợp lệ!"
        super().__init__(self.message)



def validate_string(value, field_name):
    """Kiểm tra chuỗi rỗng"""
    if not value or not value.strip():
        raise EmptyInputError(field_name)
    return value.strip()

def get_valid_number(prompt, field_name):
    """Nhập và kiểm tra số hợp lệ, không âm"""
    while True:
        try:
            raw_input = input(prompt).strip()
            if not raw_input:
                raise EmptyInputError(field_name)
                
            val = float(raw_input)
            if val < 0:
                raise NegativeNumberError(field_name)
            return val
        except ValueError:
            print(InvalidNumberError().message) 
        except VehicleValidationError as e:
            print(e.message)  