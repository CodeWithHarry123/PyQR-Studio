# 🎨 PyQR Studio

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Kivy](https://img.shields.io/badge/Kivy-2.0%2B-orange?style=for-the-badge&logo=kivy&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

**PyQR Studio** is a powerful, desktop-based QR Code generator built with Python and Kivy. It goes beyond simple black-and-white codes, allowing for deep customization including gradients, custom colors, embedded logos, and unique block shapes. Designed for designers, developers, and anyone needing professional-grade QR codes locally on their machine.

---

## 🌟 Features

*   **Deep Customization:**
    *   **Custom Block Colors:** Move away from standard black. Pick any color that matches your brand.
    *   **Gradient Backgrounds:** Create stunning visuals with vertical linear gradients (Start -> End colors).
    *   **Shape Switching:** Toggle between classic **Square** blocks and modern **Round** dots.
*   **Branding:**
    *   **Logo Embedding:** Seamlessly embed your company or personal logo into the center of the QR code.
*   **User-Friendly Interface:**
    *   Clean, vertical layout using Kivy.
    *   Real-time feedback and status updates.
    *   Simple file pickers for logos.
*   **High-Quality Output:**
    *   Generates high-resolution `.png` files suitable for print and web.
    *   Uses high-level error correction (H-Level) to ensure QR codes remain scannable even with logos.

---

## 📸 Screenshots

*(Add screenshots of your application here to show off the UI)*

| Main Interface | Color Picker | Generated Result |
|:---:|:---:|:---:|
| ![Interface](https://via.placeholder.com/300x500?text=App+Interface) | ![Picker](https://via.placeholder.com/300x500?text=Color+Picker) | ![Result](https://via.placeholder.com/300x300?text=QR+Result) |

---

## 🛠️ Installation

### Prerequisites
*   Python 3.8 or higher
*   pip (Python Package Manager)

### Step-by-Step Guide

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/PyQR-Studio.git
    cd PyQR-Studio
    ```

2.  **Create a Virtual Environment (Recommended)**
    ```bash
    # macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate

    # Windows
    python -m venv .venv
    .venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

---

## 🚀 Usage

1.  **Run the Application**
    ```bash
    python main.py
    ```

2.  **Generate a QR Code**
    *   **Enter Text:** Type the URL or text you want to encode.
    *   **Customize:** Use the "Choose Block Color" or "Choose Gradient Colors" buttons to style your QR code.
    *   **Shape:** Click "Switch Block Shape" to try round dots.
    *   **Logo:** Click "Choose Logo" to select a `.png` or `.jpg` from your computer.
    *   **Generate:** Hit "Generate QR Code".
    *   **Find:** The image will be saved as `custom_qr_code.png` in the project folder.

---

## 🏗️ Technology Stack

*   **[Python](https://www.python.org/)**: Core logic and scripting.
*   **[Kivy](https://kivy.org/)**: Cross-platform NUI development framework for the UI.
*   **[Pillow (PIL)](https://python-pillow.org/)**: Image processing for gradients and overlaying logos.
*   **[NumPy](https://numpy.org/)**: Efficient numerical arrays for gradient generation.
*   **[qrcode](https://pypi.org/project/qrcode/)**: Standard library for generating the QR matrix.

---

## 🤝 Contributing

Contributions are welcome! If you have an idea for a new feature (e.g., radial gradients, more shapes, SVG export), feel free to fork the repo and submit a PR.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Author

**Abhishek**
*   GitHub: [CodeWithHarry123](https://github.com/CodeWithHarry123)

---

*Made with ❤️ and Python.*
