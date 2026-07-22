# Trading Bot (Bybit Testnet)

This project is a command-line trading bit that places MARKET and LIMIT orders on Bybit Testnet using the official pybit SDK.

The application demonstrates modular Python design, input validation, environment variable management, logging, and exception handling.

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command-line interface using argparse
- Input validation
- Logging to file
- Environment variables using .env
- Exception handling

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_configuration.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Requirements

- Python 3.11+
- pybit
- python-dotenv

## Installation

Clone the Repository

```bash
git clone https://github.com/Salik-Ibrahim/Trading_bot
```

Install dependencies

```bash
pip install -r requirements.text
```

## Environment Variables

Create a `.env` file in the project root.

```text
BYBIT_API_KEY=your_api_key
BYBIT_API_SECRET=your_api_secret
```

## Usage

Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 50000
```

## Logging

Application logs are written to:

logs/trading_bot.log

The log file records:

- Successful orders
- Validation errors
- Unexpected exceptions

## Error Handling

The application validates:

- Trading symbol
- Quantity
- Price for LIMIT orders

Invalid input raises descriptive exceptions and logs the error.

## Limitations

Order placement depends on valid API credentials and exchange permissions.

Some accounts or regions may be restricted from accessing futures trading on the exchange testnet.

## Technologies

- Python
- argparse
- pybit
- python-dotenv
- logging
