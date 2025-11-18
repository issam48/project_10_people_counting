"""
Project 10: People Counting System
Detects and counts people in webcam feed and controls Arduino LED

Requirements:
- opencv-python
- pyserial
- numpy

Note: This uses OpenCV's built-in HOG (Histogram of Oriented Gradients) 
person detector. For better accuracy, you can use YOLO or MobileNet SSD.
"""

import cv2
import serial
import time
import numpy as np

# Configuration
ARDUINO_PORT = 'COM8'  # Change this to your Arduino COM port
BAUD_RATE = 9600
CAMERA_INDEX = 0

# Person detection parameters
MIN_PERSON_HEIGHT = 80  # Minimum height for detected person (pixels)
SCALE_FACTOR = 1.05     # Scale factor for detection (lower = more accurate but slower)
MIN_NEIGHBORS = 3       # Minimum neighbors for detection

# Initialize serial connection to Arduino
try:
    arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print(f"Connected to Arduino on {ARDUINO_PORT}")
except serial.SerialException as e:
    print(f"Error connecting to Arduino: {e}")
    exit(1)

# Initialize webcam
cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print("Error: Could not open webcam")
    exit(1)

# Initialize HOG descriptor for person detection
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

print("People Counting started! Press 'q' to quit.")
print("Using HOG person detector")

# Variables for state management
last_state = None

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Resize frame for faster processing (optional)
    # frame = cv2.resize(frame, (640, 480))
    
    # Detect people in the frame
    # Returns: (rects, weights) where rects are bounding boxes
    rects, weights = hog.detectMultiScale(
        frame,
        winStride=(8, 8),
        padding=(32, 32),
        scale=SCALE_FACTOR
    )
    
    person_count = 0
    
    # Draw bounding boxes and count people
    for i, (x, y, w, h) in enumerate(rects):
        # Filter by minimum height
        if h >= MIN_PERSON_HEIGHT:
            person_count += 1
            
            # Draw bounding box
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # Draw confidence score if available
            if len(weights) > i:
                confidence = weights[i]
                cv2.putText(frame, f"Person {person_count} ({confidence:.2f})",
                           (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            else:
                cv2.putText(frame, f"Person {person_count}",
                           (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
    # Send command to Arduino
    if person_count > 0:
        if last_state != '1':
            arduino.write(b'1')
            last_state = '1'
            print(f"People detected: {person_count} - LED ON")
    else:
        if last_state != '0':
            arduino.write(b'0')
            last_state = '0'
            print("No people detected - LED OFF")
    
    # Display status on frame
    status_text = f"People Count: {person_count}"
    status_color = (0, 255, 0) if person_count > 0 else (0, 0, 255)
    cv2.putText(frame, status_text, (10, 30),
               cv2.FONT_HERSHEY_SIMPLEX, 1, status_color, 2)
    
    if person_count > 0:
        cv2.putText(frame, "LED ON", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "LED OFF", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    
    # Show the frame
    cv2.imshow('People Counting', frame)
    
    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
arduino.close()
print("Program terminated")

