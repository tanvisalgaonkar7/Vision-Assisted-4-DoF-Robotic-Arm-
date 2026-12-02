import cv2
import numpy as np
import serial
import time

# Use the COM port from your photo
try:
    ser = serial.Serial('COM5', 9600, timeout=0.1) # Fast timeout for better FPS
    time.sleep(2)
    print("✅ High-Speed Mode Active.")
except:
    print("❌ Port Busy. Close Serial Monitor!")

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

color_ranges = {
    'RED': ([0, 120, 70], [10, 255, 255], 'R'),
    'GREEN': ([36, 100, 100], [89, 255, 255], 'G'),
    'BLUE': ([90, 50, 50], [130, 255, 255], 'B')
}

while True:
    ret, frame = cap.read()
    if not ret: break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    for name, (low, high, cmd) in color_ranges.items():
        mask = cv2.inRange(hsv, np.array(low), np.array(high))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for cnt in contours:
            if cv2.contourArea(cnt) > 8000: # Increased area to avoid accidental triggers
                print(f"🚀 Triggering {name} sequence!")
                ser.write(cmd.encode())
                
                # Wait for fast cycle to finish
                while True:
                    line = ser.readline().decode('utf-8').strip()
                    if "Cycle Complete" in line:
                        break
                break

    cv2.imshow('Fast Robot Vision', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
ser.close()
