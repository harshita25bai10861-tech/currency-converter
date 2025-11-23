# Simple Currency Converter

## Overview
This is a simple Currency Converter application built using 100% Python and Streamlit. It allows the user to convert an amount from one currency to another using predefined example exchange rates. The project is designed to be offline-friendly, beginner-friendly, and suitable as a mini project for learning Python and basic software development concepts.

---

## Features
- Clean and minimal web interface using Streamlit
- Choose **From currency** and **To currency**
- Enter the amount to convert
- Instant conversion result based on example rates
- Validation to avoid negative amounts
- Optional table displaying supported currencies and their example values in INR
- Easy to extend by updating the rate dictionary in the code

---

## Supported Currencies (Example Rates)
The project currently includes the following currencies with example values relative to INR:

- INR – Indian Rupee  
- USD – US Dollar  
- EUR – Euro  
- GBP – British Pound  
- JPY – Japanese Yen  
- AED – UAE Dirham  

> Note: These rates are hard-coded for demonstration and may not match live market rates.

---

## Tech Stack
- **Language:** Python  
- **Framework:** Streamlit  
- **Libraries:**  
  - `streamlit` for UI  
  - `pandas` for displaying the reference table  

---

## Project Structure
```text
currency-converter/
│
├─ app.py           # Main Streamlit application
├─ requirements.txt # Python package dependencies
├─ README.md        # Project documentation
└─ statement.md     # Problem statement and scope
