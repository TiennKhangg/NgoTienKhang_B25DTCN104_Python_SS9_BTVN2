express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

# chạy : express_orders.insert(0, "GE100-FAST") thì express_orders tại vị trí index đổi thành  "GE100-FAST"
# dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG" vì list trong Python đánh số từ 0, không phải từ 1.
# khi chèn  "GE100-FAST" vào đầu danh sách, "GE102-WRONG" sẽ bị đẩy xuống 1 Index 
# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() thì bỏ E103-CANCEL vao ngoặc tròn
# nếu k truyền index thì pop() tự động lấy số 0
