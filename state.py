import threading

# Cờ dừng để kết thúc quá trình đo
stop_flag = threading.Event()

# Biến lưu giá trị chiều cao đo được gần nhất
latest_height = None
