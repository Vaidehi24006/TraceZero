# TraceZero
### Context-Aware Data Loss Prevention (DLP) System

TraceZero is an intelligent, context-aware Data Loss Prevention (DLP) system that prevents accidental leakage of sensitive information by analyzing **what is being copied**, **where it is being sent**, and **which application is being used** before allowing data transfer.

---

##  Features

-  Sensitive Data Detection (Pattern Matching + NLP)
-  Real-Time Clipboard Monitoring
-  Active Application Detection
-  Communication Context Detection
-  Destination Service Detection (ChatGPT, Gemini, Gmail, Outlook, Slack, Discord, etc.)
-  Context-Aware Decision Engine
-  Automatic Clipboard Blocking
-  Event Logging
-  Lightweight & Modular Architecture

---

## 🏗️ Architecture

```
Clipboard Monitor
        │
        ▼
OCR Engine (Optional)
        │
        ▼
Sensitive Data Detector
        │
        ▼
Application Context
        │
        ▼
Communication Detector
        │
        ▼
Destination Detector
        │
        ▼
Decision Engine
        │
        ▼
Allow / Block / Log
```

---

## 📂 Project Structure

```
TraceZero/
│
├── main.py
├── config.py
├── detector.py
├── decision_engine.py
├── logger.py
├── capture_engine.py
├── ocr_engine.py
├── application_context.py
├── communication_detector.py
├── destination_detector.py
├── requirements.txt
└── logs/
```

---

## 🛠️ Tech Stack

- Python 3.10+
- psutil
- pyperclip
- pywin32
- pytesseract
- Pillow
- spaCy
- Regex
- Logging

---

## ⚙️ Workflow

1. User copies data.
2. Clipboard monitor captures the content.
3. Sensitive data detector analyzes the copied data.
4. Active application is identified.
5. Communication context is detected.
6. Destination service is recognized.
7. Decision engine evaluates the risk.
8. The system either allows or blocks the transfer.
9. The event is securely logged.

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/TraceZero.git
cd TraceZero
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 📊 Decision Logic

| Condition | Action |
|-----------|--------|
| Sensitive Data + Trusted Destination | ✅ Allow |
| Sensitive Data + Untrusted Destination | 🚫 Block |
| Non-Sensitive Data | ✅ Allow |

---

## 📁 Logs

All detected events are stored in the **logs/** directory with details including:

- Timestamp
- Active Application
- Destination Service
- Sensitivity Status
- Decision
- Reason

---

## 🔮 Future Enhancements

- Windows Service Deployment
- Machine Learning-Based Risk Scoring
- Email & File Upload Protection
- Enterprise Policy Management
- Centralized Monitoring Dashboard
- Cloud DLP Integration
- Cross-Platform Support (Linux/macOS)

---

## 👩‍💻 Authors

- Vaidehi Edaki
- Toshini Nimbarte
- Manasi Sonar
- Rugveda Thorat

---

## 📄 License

This project is developed for educational, research, and academic purposes.
```
