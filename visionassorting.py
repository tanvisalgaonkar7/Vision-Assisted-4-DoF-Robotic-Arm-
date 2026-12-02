import cv2

# Change the number from 0 to 1 (or 2 if 1 doesn't work)
# This tells OpenCV to skip the laptop camera and use the USB one
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW) 

if not cap.isOpened():
    print("❌ Camera 1 not found. Trying Camera 2...")
    cap = cv2.VideoCapture(2, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("❌ Error: No external camera detected. Check the USB connection.")
else:
    print("✅ External Camera is LIVE! Press 'q' to close.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow('External USB Camera Feed', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
# Fix for Jupyter window hanging
for i in range(5):
    cv2.waitKey(1)
