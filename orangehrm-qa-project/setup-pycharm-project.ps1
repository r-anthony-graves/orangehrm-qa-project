# OrangeHRM PyCharm QA Project Setup
# Run this from the project root in the PyCharm terminal.

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install

Write-Host "Setup complete. Run tests with: python -m pytest"
