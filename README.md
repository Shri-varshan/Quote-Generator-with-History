# Quote Generator with History

A simple application that fetches random quotes from an external API and stores each quote in a SQLite history database.

## Setup

1. Open PowerShell in `d:\PROJECTS\quote-generator-history`
2. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Start the app:
   ```powershell
   python app.py
   ```
5. Open `http://127.0.0.1:5003` in your browser.

## Usage

- Click **Get Random Quote**.
- The backend fetches a quote from `https://api.quotable.io/random`.
- Each returned quote is saved to `quotes.db`.
- The history section shows saved quotes in reverse order.
