# QR Code Reader & Access Control System

Python application for QR code detection from images and real-time webcam-based access control with logging.

## Features

- **Image Analysis**: Decode QR codes from static images with visual bounding boxes
- **Live Access Control**: Webcam-based authentication using whitelist
- **Access Logging**: Automatic timestamped logs with duplicate prevention
- **Visual Feedback**: Real-time display of access status

## Installation

```bash
pip install -r requirements.txt
```

**Note**: Install zbar library for your OS:
- **Windows**: Download from [zbar.sourceforge.net](http://zbar.sourceforge.net/)
- **Linux**: `sudo apt-get install libzbar0`
- **macOS**: `brew install zbar`

## Usage

### QR Image Analyzer
```bash
python qr_analyzer.py
```
Place images in `QR_images/` folder. Displays decoded data and coordinates.

### Access Control System
```bash
python access_control.py
```

1. Create `whitelist.txt` with authorized user IDs (one per line)
2. Show QR codes to webcam
3. Press `q` to quit

Access attempts logged to `log.txt` in format: `user_id,timestamp`

## Configuration

- `time_between_logs_th = 5`: Seconds between duplicate logs
- `input_dir`: Path to QR code images folder
- Update camera index if needed: `cv2.VideoCapture(0)`

## Troubleshooting

- **No detection**: Check lighting and zbar installation
- **Webcam issues**: Try different camera index or remove `cv2.CAP_DSHOW` on non-Windows systems