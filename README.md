# 📈 Financial Portfolio Management System

A modular and scalable backend architecture designed to manage diverse financial assets. This project demonstrates the application of **Object-Oriented Programming (OOP)** principles in Python alongside a robust **PostgreSQL** relational database schema.

## 🛠️ Tech Stack & Methodology

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Language** | Python 3.x | Core Logic & OOP Architecture |
| **Database** | PostgreSQL | Relational Schema & Data Integrity |
| **Modeling** | ABC (Abstract Base Classes) | Abstraction & Interface Management |
| **Management** | Scrum / Agile | Systematic Development Process |

## 🚀 Key Engineering Features

The system is built with a focus on maintainability and scalability, reflecting professional standards expected in financial technologies:

* **Advanced OOP Architecture (Turkish Codebase):**
    * **Abstraction:** Utilizes the `IHesaplanabilir` interface for consistent profit/loss calculations across all assets.
    * **Inheritance:** Specific asset types like `NakitVarlik` (Cash), `HisseSenedi` (Stock), and `KriptoVarlik` (Crypto) inherit core attributes from the `Varlik` base class.
    * **Polymorphism:** The `Portfoy` (Portfolio) class processes various asset types dynamically at runtime using shared methods like `karZararHesapla`.
* **Relational Database Design:**
    * **ACID Compliance:** Ensures reliable transaction processing and data consistency within the `Cuzdan` (Wallet) and `Varliklar` (Assets) tables.
    * **Normalization:** Structured schema separates Users, Wallets, and Assets to eliminate redundancy.
    * **Performance:** Optimized with database indexes for fast query execution on transaction history (`IslemGecmisi`).

## 📁 Project Structure

* `main.py`: Contains the core application logic, including the `Varlik` hierarchy and the reporting engine.
* `schema.sql`: Defines the PostgreSQL database structure, including ENUM types and relational constraints.

## 📊 Sample JSON Report Output
The system generates a detailed financial overview. Even with a Turkish codebase, the output is structured for global financial reporting:
```json
{
    "toplam_portfoy_degeri": 52700.0,
    "dagilim_ozeti": {
        "NakitVarlik": "%64.52",
        "HisseSenedi": "%28.98",
        "KriptoVarlik": "%6.5"
    },
    "varliklar": [
        {
            "isim": "Amerikan Doları",
            "sembol": "USD",
            "anlik_toplam_deger": 34000.0,
            "kar_zarar_yuzdesi": 4.62
        },
        {
            "isim": "Türk Hava Yolları",
            "sembol": "THYAO",
            "anlik_toplam_deger": 15275.0,
            "kar_zarar_yuzdesi": 22.2
        },
        {
            "isim": "Bitcoin",
            "sembol": "BTC",
            "anlik_toplam_deger": 3425.0,
            "kar_zarar_yuzdesi": 14.17
        }
    ]
}
👨‍💻 About the Developer
Muhammed Emin

Software Engineering Student at Fırat University.

Project Coordinator at FÜMİS (Management and Informatics Society).

Experienced Scrum Master for data-driven projects (e.g., Diabetes Risk Classification System).

Focusing on DevOps, Cloud Engineering, and MLOps.
