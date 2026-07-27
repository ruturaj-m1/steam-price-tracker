# 🎮 Steam Price Tracker

A Python-based application that monitors Steam game prices and notifies users via email when a game's price falls below a specified target price.

The application uses the Steam Store API to retrieve game information and falls back to Selenium-based web scraping when necessary. User data and subscriptions are stored locally using JSON files.

---

# Features

- 🔐 User registration and authentication with salted, hashed passwords
- 🎮 Search for Steam games
- 💰 Retrieve current game prices
- 🎯 Set target price alerts
- 📧 Email notifications when a target price is reached
- 🔄 Automatic fallback to Selenium if the Steam API is unavailable
- 📂 JSON-based local data storage
- 🧪 Unit, API, Integration, and UI testing using Pytest

---

# Tech Stack

- Python 3.10+
- Selenium
- Requests
- WebDriver Manager
- PyYAML
- python-dotenv
- Pytest

---

# Project Structure

```text
steam-price-tracker/
│
├── api/
│   ├── api_client.py
│   ├── steam_api.py
│   └── validators.py
│
├── config/
│   ├── browser_config.py
│   ├── config.py
│   ├── email_config.py
│   └── settings.yaml
│
├── data/
│   ├── games.json
│   ├── price_history.json
│   └── users.json
│
├── database/
│   ├── game_repository.py
│   ├── history_repository.py
│   └── json_store.py
│
├── pages/
│   ├── base_page.py
│   ├── game_page.py
│   ├── home_page.py
│   └── search_page.py
│
├── services/
│   ├── email_service.py
│   ├── price_checker.py
│   ├── scheduler.py
│   └── steam_service.py
│
├── tests/
│   ├── api/
│   │   ├── test_api_response.py
│   │   └── test_steam_api.py
│   ├── integration/
│   │   ├── test_price_checker.py
│   │   └── test_steam_service.py
│   ├── ui/
│   │   ├── test_game_page.py
│   │   ├── test_home_page.py
│   │   ├── test_launch.py
│   │   └── test_search_game.py
│   └── unit/
│       ├── test_database.py
│       ├── test_email_service.py
│       ├── test_game_repository.py
│       ├── test_history_repository.py
│       └── test_retry.py
│
├── utils/
│   ├── auth.py
│   ├── driver_factory.py
│   ├── exceptions.py
│   ├── helpers.py
│   ├── logger.py
│   └── retry.py
│
├── .github/
│   └── workflows/
│       └── pytest.yml
│
├── .env.example
├── .gitignore
├── conftest.py
├── LICENSE
├── main.py
├── pytest.ini
├── README.md
└── requirements.txt
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/ruturaj-m1/steam-price-tracker.git
cd steam-price-tracker
```

Create and activate a virtual environment.

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

> **Note:** If you are using Gmail, generate an App Password instead of using your account password.

---

# Configuration

Application settings are stored in:

```text
config/settings.yaml
```

The configuration file allows you to customize:

- Steam API endpoint
- Steam Store URL
- Browser settings
- Headless mode
- Retry attempts
- Timeouts
- Email configuration

---

# Running the Application

Start the application:

```bash
python main.py
```

Example:

```text
Do you have an account? (y/n): n

Email: test@gmail.com

Choose a password: *****

Confirm password: *****

Account created for test@gmail.com!

You have no game subscriptions yet.

Enter Game Name for notification: meccha chameleon

Enter Target Price: 200
```

The application will:

1. Register or authenticate the user.
2. Search for the requested Steam game.
3. Retrieve the current game price.
4. Save the user's subscription.
5. Monitor the game's price.
6. Send an email notification when the target price is reached.

---

# Running Tests

Run all tests:

```bash
pytest
```

Run unit tests:

```bash
pytest tests/unit
```

Run API tests:

```bash
pytest tests/api
```

Run integration tests:

```bash
pytest tests/integration
```

Run UI tests:

```bash
pytest tests/ui
```

Run a specific test:

```bash
pytest tests/unit/test_game_repository.py
```

Run tests with verbose output:

```bash
pytest -v
```

---

# Application Workflow

```text
                +----------------------+
                |        User          |
                +----------------------+
                           |
                           v
                Register / Login
                           |
                           v
                  Search for a Game
                           |
                           v
                 Steam Store API Request
                      /             \
                     /               \
               Success             Failure
                  |                   |
                  |           Selenium Scraper
                  |                   |
                  +---------+---------+
                            |
                            v
                  Retrieve Current Price
                            |
                            v
                  Save User Subscription
                            |
                            v
                 Monitor Game Price
                            |
                            v
                 Send Email Notification
```

---

# Testing

The project includes the following test suites:

- Unit Tests
- API Tests
- Integration Tests
- UI Tests

All tests are implemented using **Pytest** to ensure the reliability of the application's functionality.

---

# Continuous Integration

A GitHub Actions workflow (`.github/workflows/pytest.yml`) runs the full Pytest suite automatically on every push and pull request to `main`.

---

# Future Enhancements

- Support for SQLite or PostgreSQL
- Continuous background price monitoring
- Desktop GUI
- Discord notifications
- Telegram notifications
- Docker support

---

# License

This project is licensed under the [MIT License](LICENSE).

Steam® is a registered trademark of Valve Corporation. This project is not affiliated with or endorsed by Valve Corporation.