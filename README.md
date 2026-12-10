# Gas-Leak-Detection-System
Arduino-based gas leakage detection and web monitoring system
# 🔥 Gas Leak Detection and Monitoring System

## 📌 Project Overview

The **Gas Leak Detection and Monitoring System** is an Arduino-based safety monitoring project designed to detect the presence of combustible gases using an MQ-2 gas sensor.

The system monitors gas levels and provides visual and audio alerts when the detected gas concentration crosses a predefined threshold. It also integrates a web-based dashboard using Python Flask to display monitoring information.

## 🎯 Objectives

- Detect the presence of combustible gases using an MQ-2 sensor.
- Monitor gas sensor readings in real time.
- Provide alerts when readings exceed a predefined threshold.
- Display monitoring information through a web dashboard.
- Demonstrate the integration of embedded systems and web technologies.

## 🛠️ Hardware Components

| Component | Purpose |
|---|---|
| Arduino UNO | Main microcontroller |
| MQ-2 Gas Sensor | Gas detection |
| Green LED | Normal condition indicator |
| Red LED | Warning indicator |
| Buzzer | Audio alert |
| Servo Motor | Demonstration of automated response |
| Connecting Wires | Circuit connections |
| Breadboard | Circuit prototyping |

## 💻 Software and Technologies

- Arduino IDE – Microcontroller programming
- Embedded C/C++ – Arduino programming
- Python – Backend development
- Flask – Web application framework
- HTML – Webpage structure
- CSS – Website styling
- JavaScript – Dashboard functionality
- Visual Studio Code – Development environment

## ⚙️ Working Principle

1. The MQ-2 sensor detects changes associated with combustible gases in the surrounding environment.
2. The sensor provides an analog signal to the Arduino UNO.
3. Arduino reads the sensor output and compares it with a predefined threshold.
4. Under normal conditions, the green LED indicates the normal state.
5. When the reading exceeds the configured threshold, the red LED and buzzer provide an alert.
6. The servo motor demonstrates an automated response.
7. Sensor readings are communicated to a Python Flask application for display on the web dashboard.

## ✨ Key Features

- MQ-2-based gas detection.
- Real-time sensor monitoring.
- Threshold-based warning system.
- Visual alerts using LEDs.
- Audio alerts using a buzzer.
- Servo-based automated response demonstration.
- Web-based monitoring dashboard.

## 🔌 System Architecture

**MQ-2 Sensor → Arduino UNO → Serial Communication → Python Flask Backend → Web Dashboard**

## 📂 Project Structure

```text
GAS_LEAK_MONITORING/
│
├── Arduino/
│   └── gas_monitoring.ino
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── app.py
├── README.md
└── requirements.txt
```

*Note: Adjust this structure to match your actual project folders and filenames.*

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/iamrithush2008-create/Gas-Leak-Detection-System.git
```

### 2. Open the Project

Open the downloaded project folder in Visual Studio Code.

### 3. Install Python Dependencies

```bash
pip install flask pyserial
```

### 4. Upload Arduino Code

- Open the Arduino sketch in Arduino IDE.
- Connect the Arduino UNO.
- Select the correct board and COM port.
- Upload the program.

### 5. Run the Flask Application

```bash
python app.py
```

Open the local dashboard using the address displayed by Flask in your terminal.

## 🔬 Applications

- Educational embedded-system projects.
- Gas monitoring demonstrations.
- IoT and automation learning.
- Industrial safety system prototyping.

## 🔮 Future Improvements

- Wireless monitoring using Wi-Fi connectivity.
- Cloud-based data storage.
- Mobile application integration.
- Historical sensor data visualization.
- Improved calibration and sensor accuracy.
- Remote alert notifications.

## ⚠️ Safety Disclaimer

This is an educational prototype, not a certified gas safety device. It must not replace approved gas detectors, industrial safety systems, or professional leak detection equipment. Do not use it as the sole means of protecting people or property.

## 👨‍💻 Developer

**Rithush A.**

Electronics Engineering (VLSI and Design)  
KPR Institute of Engineering and Technology

## 📜 License

This project is available for educational and learning purposes. Add an appropriate open-source license if you intend to permit reuse and redistribution.
