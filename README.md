# Network Device Inventory Management System

A beginner-friendly web application to record network devices such as routers, switches, firewalls, access points, and servers.

## Features
- View all devices
- Add, edit, and delete devices
- Search by device name, IP address, or device type
- Save information in SQLite
- Includes three sample records and basic automated tests

## Technologies
Python, Flask, SQLite, HTML, CSS, and Pytest.

## Run on Windows
1. Install Python 3.10+ and VS Code.
2. Extract this ZIP and open the `Network-Inventory` folder in VS Code.
3. Open the VS Code terminal and run:

   ```bash
   python -m venv venv
   ```

4. Activate the environment in PowerShell:

   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   Or use Command Prompt:

   ```cmd
   venv\\Scripts\\activate.bat
   ```

5. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the application:

   ```bash
   python app.py
   ```

7. Open `http://127.0.0.1:5000` in your browser.

## Run automated tests
With the virtual environment active, run:

```bash
pytest -q
```

## How it works
Flask receives browser requests. The Python routes read or update records in the SQLite database. HTML templates display the device list and forms. CSS controls the page design.

## Suggested improvements
After you understand the starter code, add IP address validation, a device details page, login, a JSON REST API, Docker, and a GitHub Actions workflow.

## Important
This is an inventory application, not a live monitoring tool. It does not connect to network devices. Use only device information you are authorized to manage.
