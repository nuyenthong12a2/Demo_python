class Vehicle:
    def __init__(self, vehicle_id, vehicle_name, license_plate, base_maintenance_fee, kilometers, cost_per_km):
        self.id = vehicle_id 
        self.vehicle_name = vehicle_name
        self.license_plate = license_plate
        self.base_maintenance_fee = base_maintenance_fee
        self.kilometers = kilometers
        self.cost_per_km = cost_per_km
        
    
        self.total_maintenance_cost = 0.0
        self.maintenance_type = ""
        
        self.calculate_maintenance_cost()
        self.classify_maintenance()

    def calculate_maintenance_cost(self):
        """Tổng chi phí = Phí cố định + Số km * Chi phí mỗi km"""
        self.total_maintenance_cost = self.base_maintenance_fee + (self.kilometers * self.cost_per_km)

    def classify_maintenance(self):
        """Phân loại chi phí bảo trì"""
        cost = self.total_maintenance_cost
        if cost < 1000000:
            self.maintenance_type = "Thấp"
        elif cost < 5000000:
            self.maintenance_type = "Trung bình"
        elif cost < 15000000:
            self.maintenance_type = "Cao"
        else:
            self.maintenance_type = "Rất cao"


class VehicleManager:
    def __init__(self):
        self.vehicles = []  

    def is_id_exist(self, vehicle_id):
        return any(v.id.strip().lower() == vehicle_id.strip().lower() for v in self.vehicles)

    def is_license_plate_exist(self, license_plate):
        return any(v.license_plate.strip().lower() == license_plate.strip().lower() for v in self.vehicles)

    def show_all(self):
        """Chức năng 1: Hiển thị danh sách dạng bảng"""
        if not self.vehicles:
            print("\nDanh sách phương tiện đang rỗng!")
            return

        print("\n" + "="*115)
        print(f"{'Mã PT':<10} | {'Tên phương tiện':<20} | {'Biển số xe':<12} | {'Phí cố định':<12} | {'Số km':<10} | {'Đơn giá/km':<10} | {'Tổng chi phí':<15} | {'Phân loại':<10}")
        print("="*115)
        for v in self.vehicles:
            print(f"{v.id:<10} | {v.vehicle_name:<20} | {v.license_plate:<12} | {v.base_maintenance_fee:<12,.0f} | {v.kilometers:<10,.1f} | {v.cost_per_km:<10,.0f} | {v.total_maintenance_cost:<15,.0f} | {v.maintenance_type:<10}")
        print("="*115)

    def delete_vehicle(self):
        """Chức năng 4: Xóa phương tiện"""
        print("\n--- XÓA PHƯƠNG TIỆN ---")
        vehicle_id = input("Nhập mã phương tiện cần xóa: ").strip()
        
        target = next((v for v in self.vehicles if v.id.lower() == vehicle_id.lower()), None)
        if not target:
            print("Không tìm thấy phương tiện cần xóa!")
            return

        confirm = input(f" Có muốn xóa phương tiện này không? (Y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            self.vehicles.remove(target)
            print("Xóa phương tiện thành công!")
        elif confirm in ['n', 'no']:
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_vehicle(self):
        """Chức năng 5: Tìm kiếm gần đúng"""
        print("\n--- TÌM KIẾM PHƯƠNG TIỆN ---")
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        
        if not keyword:
            print("Từ khóa không được để trống!")
            return

        results = [v for v in self.vehicles if keyword in v.vehicle_name.lower() or keyword in v.license_plate.lower()]
        if not results:
            print("Không tìm thấy phương tiện phù hợp!")
            return

        print(f"\nTìm thấy {len(results)} kết quả:")
        for v in results:
            print(f"- {v.vehicle_name} [{v.license_plate}] -> Tổng chi phí: {v.total_maintenance_cost:,.0f} VND")