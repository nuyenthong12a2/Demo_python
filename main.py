from models import Vehicle, VehicleManager
from validators import get_valid_number, validate_string, VehicleValidationError

def show_menu():
    """Hiển thị menu chính của chương trình"""
    print("\n" + "="*30)
    print("  =========  MENU   ============")
    print("="*30)
    print("1. Hiển thị danh sách phương tiện")
    print("2. Thêm phương tiện mới")
    print("3. Cập nhật phương tiện")
    print("4. Xóa phương tiện")
    print("5. Tìm kiếm phương tiện")
    print("6. Thoát")
    print("="*30)

def main():
    manager = VehicleManager()

    
    manager.vehicles.append(Vehicle("PT001", "Xe tải Hyundai", "30A-12345", 500000, 150, 4000))
    manager.vehicles.append(Vehicle("PT002", "Xe khách Thaco", "30A-67890", 1200000, 2500, 5500))

    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            manager.show_all()
            
        elif choice == '2':
            print("\n--- THÊM PHƯƠNG TIỆN MỚI ---")
            
           
            while True:
                try:
                    vehicle_id = input("Nhập mã phương tiện: ")
                    vehicle_id = validate_string(vehicle_id, "Mã phương tiện")
                    
                    if manager.is_id_exist(vehicle_id):
                        print("Lỗi: Mã phương tiện đã tồn tại trên hệ thống!")
                        continue
                    break
                except VehicleValidationError as e:
                    print(e.message)

         
            while True:
                try:
                    vehicle_name = input("Nhập tên phương tiện: ")
                    vehicle_name = validate_string(vehicle_name, "Tên phương tiện")
                    break
                except VehicleValidationError as e:
                    print(e.message)

           
            while True:
                try:
                    license_plate = input("Nhập biển số xe: ")
                    license_plate = validate_string(license_plate, "Biển số xe")
                    
                    if manager.is_license_plate_exist(license_plate):
                        print("Lỗi: Biển số xe đã tồn tại trên hệ thống!")
                        continue
                    break
                except VehicleValidationError as e:
                    print(e.message)

            
            base_fee = get_valid_number("Nhập phí bảo trì cố định: ", "Phí bảo trì cố định")
            kilometers = get_valid_number("Nhập số km đã đi: ", "Số km đã đi")
            cost_per_km = get_valid_number("Nhập chi phí bảo trì mỗi km: ", "Chi phí bảo trì mỗi km")

           
            new_v = Vehicle(vehicle_id, vehicle_name, license_plate, base_fee, kilometers, cost_per_km)
            manager.vehicles.append(new_v)
            print("\nThêm phương tiện thành công!")

        elif choice == '3':
            print("\n--- CẬP NHẬT PHƯƠNG TIỆN ---")
            vehicle_id = input("Nhập mã phương tiện cần cập nhật: ").strip()
            
           
            target = next((v for v in manager.vehicles if v.id.lower() == vehicle_id.lower()), None)
            if not target:
                print("Không tìm thấy phương tiện cần cập nhật!")
                continue

            print(f"Đang cập nhật cho xe: {target.vehicle_name} ({target.license_plate})")
            
          
            target.base_maintenance_fee = get_valid_number("Nhập phí bảo trì cố định mới: ", "Phí bảo trì cố định")
            target.kilometers = get_valid_number("Nhập số km đã đi mới: ", "Số km đã đi")
            target.cost_per_km = get_valid_number("Nhập chi phí bảo trì mỗi km mới: ", "Chi phí bảo trì mỗi km")

       
            target.calculate_maintenance_cost()
            target.classify_maintenance()
            print("Cập nhật phương tiện thành công!")

        elif choice == '4':
            manager.delete_vehicle()
            
        elif choice == '5':
            manager.search_vehicle()
            
        elif choice == '6':
            print("\n Kết thúc chương trình . Hẹn gặp lại !")
            break
            
        else:
            print("\nLỗi: Nhập sai lựa chọn menu! Vui lòng chọn lại từ 1 đến 6.")

if __name__ == "__main__":
    main()