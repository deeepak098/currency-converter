# 💱 Currency Converter

A modern Currency Converter web application built using **Python** and **Streamlit**. This application fetches real-time exchange rates from a free Exchange Rate API and converts any amount between two currencies instantly.

---

## 🚀 Features

- 🌍 Convert between multiple international currencies
- ⚡ Live exchange rates using a free API
- 💻 Built completely in Python
- 🎨 Clean and modern Streamlit interface
- 🔄 Fast and accurate currency conversion
- 📱 Responsive and easy-to-use design

---

## 📂 Project Structure

```
Currency-Converter/

│── app.py              # Streamlit frontend
│── converter.py        # Backend logic and API calls
│── .env                # Environment variables
│── requirements.txt    # Project dependencies
│── README.md
```

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Requests
- Python Dotenv
- Exchange Rate API

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Currency-Converter.git
```

### 2. Move into the project folder

```bash
cd Currency-Converter
```

### 3. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python3 -m streamlit run app.py
```

---

## 📖 How It Works

1. The user enters an amount.
2. The user selects the source currency.
3. The user selects the target currency.
4. Streamlit sends the data to the backend (`converter.py`).
5. The backend calls the Exchange Rate API.
6. The API returns the latest exchange rate in JSON format.
7. The backend calculates the converted amount.
8. Streamlit displays the result to the user.

---

## 🔄 Project Workflow

```
User
   │
   ▼
Streamlit Frontend (app.py)
   │
   ▼
Backend Logic (converter.py)
   │
   ▼
Exchange Rate API
   │
   ▼
Latest Exchange Rates
   │
   ▼
Converted Amount
   │
   ▼
Display Result
```

---



## 📚 What I Learned

While building this project, I learned:

- Working with REST APIs
- Sending HTTP GET requests using Requests
- Reading and processing JSON responses
- Building interactive web applications using Streamlit
- Separating frontend and backend logic
- Creating clean and reusable Python functions
- Organizing a Python project professionally

---

## 🔮 Future Improvements

- 🔄 Swap Currency button
- ⭐ Favorite currencies
- 📈 Exchange rate history
- 🌙 Dark mode
- 📊 Conversion history
- 💹 Currency trend charts
- 🌍 Support for all global currencies

---

## 👨‍💻 Author

**Deepak Saladi**

GitHub: https://github.com/deeepak098

---

## ⭐ If you like this project

If you found this project helpful, consider giving it a ⭐ on GitHub!