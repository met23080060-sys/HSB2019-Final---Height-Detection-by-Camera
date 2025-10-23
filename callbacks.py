import threading
from lithink.calibration import calibration_mode
from lithink.measure import measurement_mode 
from lithink.audio import speak
from lithink import state  
import os

# Camera ID mặc định nếu không được truyền từ GUI (nên được truyền)
DEFAULT_CAMERA_ID = 1

def start_calibration(real_height_cm, camera_id=DEFAULT_CAMERA_ID): 
    """Chạy calibration trong thread riêng"""
    def run_calibration():
        calibration_mode(real_height_cm, camera_id) # Truyền real_height_cm đã nhập
    threading.Thread(target=run_calibration, daemon=True).start()

def start_measure(camera_id=DEFAULT_CAMERA_ID):
    """Chạy measurement trong thread riêng"""
    def run_measure():
        # Không cần speak("Measurement started") vì nó nằm trong measurement_mode
        measurement_mode(camera_id)
    threading.Thread(target=run_measure, daemon=True).start()

def stop_measure():
    """Dừng measurement: set cờ hoặc logic dừng loop"""
    speak("Stopping measurement")
    state.stop_flag.set() 

def save_data():
    """Lưu dữ liệu measurement"""
    # <--- TOÀN BỘ LOGIC ĐÃ ĐƯỢC THÊM VÀO ---
    filename = "height_results.txt"
    try:
        if state.latest_height is not None:
            with open(filename, "a", encoding="utf-8") as f:
                f.write(f"{state.latest_height:.2f} cm\n")
            speak("Data saved")
            # Reset lại giá trị sau khi lưu để tránh lưu trùng
            state.latest_height = None 
        else:
            speak("Không có dữ liệu để lưu")
    except Exception as e:
        print(f"Lỗi khi lưu dữ liệu: {e}")
        speak("Lỗi khi lưu dữ liệu")
    # -----------------------------------------

def reset_calibration():
    """Xóa file calibration_value.txt"""
    filename = "calibration_value.txt"
    try:
        if os.path.exists(filename):
            os.remove(filename)
            speak("Calibration đã được reset. Vui lòng chạy Calibration lại.")
        else:
            speak("Không tìm thấy file calibration để reset.")
    except Exception as e:
        print(f"Lỗi khi reset calibration: {e}")
        speak("Lỗi khi reset calibration")

def exit_app(root):
    """Đóng ứng dụng"""
    speak("Exiting application")
    root.quit()
    root.destroy()