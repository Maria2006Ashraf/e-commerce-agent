# E-Commerce WhatsApp AI Agent

An AI-powered WhatsApp shopping assistant built with Python, Gemini API, Neonize, and FastAPI.

## Project Overview

This project is an intelligent WhatsApp chatbot designed to help customers interact with an e-commerce store.

Customers can communicate with the bot through WhatsApp to browse products, check categories, manage their shopping carts, place orders, and track their orders.

Google Gemini is used to understand customer messages and decide which store functions should be executed.

## Features

- Display product categories.
- Search for products.
- View product details.
- View customer shopping carts.
- Add products to the cart.
- Remove items from the cart.
- Clear the shopping cart.
- Checkout and place orders.
- Track existing orders.
- Cancel orders.
- Maintain conversation history for customers.

## Technologies Used

- Python
- Google Gemini API
- Neonize
- FastAPI
- Requests
- SQLite
- Python-dotenv

## Project Structure

```text
e-commerce-agent/
│
├── backend/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── seed_data.py
│
├── agent.py
├── bot.py
├── tools.py
├── chat_simulate.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Maria2006Ashraf/e-commerce-agent.git
```

2. Open the project directory:

```bash
cd e-commerce-agent
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment:

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install the required packages:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.8-flash
```

Never upload your actual API key or `.env` file to GitHub.

## Running the Project

Start the FastAPI backend:

```bash
uvicorn backend.main:app --reload
```

Run the WhatsApp bot in another terminal:

```bash
python bot.py
```

Follow the WhatsApp pairing instructions if required.

## API Documentation

After starting the backend, open:

```text
http://127.0.0.1:8000/docs
```

## Author

Maria Ashraf

GitHub: https://github.com/Maria2006Ashraf