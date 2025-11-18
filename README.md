# Project 10: People Counting System

## Description
Detects and counts people in webcam feed using OpenCV HOG person detector and controls Arduino LED.

## Hardware Setup
- Arduino Uno/Nano
- LED connected to pin 13 (with 220Ω resistor)
- USB cable for Arduino
- Webcam

## Software Setup
1. Install dependencies: `pip install opencv-python pyserial numpy`
2. Upload `arduino_code.ino` to your Arduino
3. Update `ARDUINO_PORT` in `main.py`
4. Run: `python main.py`

## How It Works
- Uses HOG (Histogram of Oriented Gradients) person detector
- Detects people in webcam feed
- Counts detected people
- People count > 0 → sends '1' → LED ON
- People count = 0 → sends '0' → LED OFF

## Adjusting Detection
Modify parameters in `main.py`:
- `MIN_PERSON_HEIGHT`: Minimum height for valid detection
- `SCALE_FACTOR`: Detection scale (lower = more accurate, slower)
- `MIN_NEIGHBORS`: Minimum neighbors for detection

## Notes
- HOG detector works best with full-body view
- Performance depends on frame size and processing power
- For better accuracy, consider using YOLO or MobileNet SSD
- Ensure good lighting and clear view of people

## Alternative: Using YOLO
For better accuracy, you can replace HOG with YOLO:
1. Download YOLO weights and config files
2. Use `cv2.dnn.readNet()` to load YOLO model
3. Process frames through YOLO network
4. Filter detections for "person" class

