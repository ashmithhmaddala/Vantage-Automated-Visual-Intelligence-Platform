# 👁️ Vantage: Automated Visual Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Automation-45ba4b?style=for-the-badge&logo=playwright&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

## 🚀 Overview

**Vantage** is a high-performance, asynchronous visual reconnaissance tool designed for cybersecurity professionals, bug bounty hunters, and system administrators. It automates the process of capturing screenshots, analyzing web interfaces, and classifying targets based on visual and structural heuristics.

Unlike traditional text-based recon tools, this project focuses on **Visual Intelligence**, allowing analysts to quickly identify high-value targets such as Login Portals, Admin Panels, and Dashboards across large datasets of URLs.

## ✨ Key Features

*   **⚡ Asynchronous Architecture:** Built on **FastAPI** and **AsyncIO**, enabling concurrent scanning of multiple targets with minimal resource overhead.
*   **📸 High-Fidelity Capture:** Utilizes **Microsoft Playwright** for accurate rendering of modern, JavaScript-heavy web applications (SPA, React, Vue, etc.).
*   **🧠 Intelligent Classification:** Implements a heuristic engine to automatically tag pages as:
    *   `Login Portal`
    *   `Admin Panel`
    *   `Dashboard`
    *   `Default/Setup Page`
    *   `Error/Unreachable`
*   **🖥️ Interactive Web Dashboard:** A modern, responsive UI for real-time monitoring, detailed inspection, and visual reporting.
*   **🛡️ Robust Error Handling:** Automatically handles SSL/TLS errors, timeouts, and network unreachable states to ensure continuous operation.

## 🛠️ Technical Stack

*   **Backend:** Python 3.12, FastAPI, Uvicorn
*   **Automation Engine:** Playwright (Headless Chromium)
*   **Frontend:** HTML5, CSS3 (Inter Font), Vanilla JavaScript (Fetch API)
*   **Concurrency:** Python `asyncio` with Windows Proactor Event Loop support

## 📦 Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/screenshot-recon.git
    cd screenshot-recon
    ```

2.  **Set up Virtual Environment**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    playwright install chromium
    ```

## 🚀 Usage

1.  **Start the Server**
    ```bash
    python server.py
    ```

2.  **Access the Dashboard**
    Open your browser and navigate to:
    `http://127.0.0.1:8000`

3.  **Perform Recon**
    *   Enter a list of URLs (one per line).
    *   Click **Start Recon Scan**.
    *   View results in real-time as the engine captures and classifies each target.

## 🔍 How It Works

1.  **Ingestion:** The user submits a list of target URLs via the web interface.
2.  **Orchestration:** The FastAPI backend dispatches asynchronous tasks to the browser engine.
3.  **Rendering:** Playwright launches a headless browser context to visit the site, waiting for the DOM to settle.
4.  **Analysis:**
    *   **Visual:** A full-page screenshot is captured and stored.
    *   **Structural:** The HTML content is parsed to detect keywords (e.g., "Sign In", "Dashboard", "Admin") and specific input fields (password types).
5.  **Presentation:** Results are pushed back to the frontend, displaying the screenshot, status code, response time, and classification tag.

## 🔮 Future Roadmap

*   [ ] **AI/ML Integration:** Replace heuristic classification with a Computer Vision model (CNN) for higher accuracy.
*   [ ] **Report Export:** Generate PDF or HTML reports for client delivery.
*   [ ] **Database Integration:** Persist scan history using SQLite or PostgreSQL.
*   [ ] **Cloud Deployment:** Dockerize the application for easy deployment on AWS/Azure.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
