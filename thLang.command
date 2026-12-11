#!/bin/bash
PROJECT_DIR="$HOME/PycharmProjects/thLang"

if [ ! -d "$PROJECT_DIR" ]; then
    echo "Project directory not found: $PROJECT_DIR"
    read -r -p "Press Enter to close this window..."
    exit 1
fi

cd "$PROJECT_DIR" || exit 1

if [ ! -x ".venv/bin/python" ]; then
    echo "Virtual environment .venv not found. Install the project dependencies first."
    read -r -p "Press Enter to close this window..."
    exit 1
fi

(sleep 2; open -g http://127.0.0.1:8000) &
exec .venv/bin/python manage.py runserver --noreload
