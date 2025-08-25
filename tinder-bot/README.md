# Tinder Auto-Swipe Bot

Automates the "Like" action on Tinder using Selenium and `undetected-chromedriver`, bypassing bot detection by leveraging a pre-authenticated Chrome session.

---

## 📌 Overview

This project is a refined version of a Python automation exercise from a Udemy course (Class 50). The original approach attempted to log into Tinder via Facebook, but modern platforms like Google and Facebook now implement aggressive bot detection and security layers that block automated logins.

To solve this, the bot uses a persistent Chrome profile that is already logged into Tinder. This avoids re-authentication and ensures smoother automation without triggering bot defenses.

---

## ✅ What It Does

- Launches Chrome with a pre-authenticated user profile  
- Opens Tinder and waits for the page to load  
- Locates the "Like" button via XPath  
- Clicks the button every second until manually stopped  
- Avoids login issues by reusing an existing session  

---

## 🗂️ Project Structure

```
tinder-bot/
├── src/
│   └── tinder_bot.py         # Core bot logic
├── main.py                   # Entry point
├── requirements.txt          # Dependencies
├── README.md                 # This documentation
```

---

## ⚙️ Installation

1. **Clone the repository**

```bash
git clone https://github.com/your-username/tinder-bot.git
cd tinder-bot
```

2. **(Optional) Create a virtual environment**

```bash
python -m venv venv
venv\Scripts\activate   # On Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

---

## 🔐 Session Setup (Important)

To bypass Tinder’s bot detection:

1. Open Chrome manually and log into Tinder using your Google account  
2. Ensure you're fully logged in and Tinder is working  
3. Close Chrome  
4. Locate your Chrome user data directory (e.g.):  
   `C:\Users\<YourUser>\AppData\Local\Google\Chrome\User Data`  
5. Set this path in `main.py` under `PROFILE_PATH`  
6. Confirm the profile name (usually `"Default"`) matches the one in `tinder_bot.py`

---

## 📝 Files to Configure

### `main.py`

Update these variables:

```python
PROFILE_PATH = r"C:\ScrapingProfiles\TinderProfile"
SWIPE_XPATH = '//*[@id="main-content"]/div[1]/div/div/div[4]/div/div[4]/button'
```

- `PROFILE_PATH`: Path to your Chrome profile already logged into Tinder  
- `SWIPE_XPATH`: XPath of the "Like" button (may change if Tinder updates its UI)

### `src/tinder_bot.py`

Contains the `TinderBot` class. You generally don’t need to modify this unless you want to extend the bot’s behavior.

---

## 📦 Dependencies

Already included in `requirements.txt`:

- `undetected-chromedriver>=3.5.2`  
- `selenium>=4.12.0`  
- `requests>=2.31.0`  
- `setuptools>=68.0.0`

---

## 🚀 Running the Bot

```bash
python main.py
```

The bot will:

- Open Tinder  
- Wait 10 seconds  
- Start clicking the "Like" button every second  
- Stop when you press Enter in the terminal

---

## ⚠️ Notes

- XPath may change if Tinder updates its UI — inspect the "Like" button and update `SWIPE_XPATH` if needed  
- This bot does **not** send messages or scrape user data  



