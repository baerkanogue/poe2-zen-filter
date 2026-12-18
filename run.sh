#!/usr/bin/env bash

if [ ! -t 0 ]; then
    konsole -e "$0" "$@"
    exit
fi

set -e
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

VENV_PATH="./.venv"
are_modules_installed=true

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python not detected. Please install Python."
    exit 1
fi

if [ ! -x "$VENV_PATH/bin/python" ]; then
    are_modules_installed=false
    echo "Preparing Python's virtual environment..."
    python3 -m venv "$VENV_PATH"
fi

if [ "$are_modules_installed" = false ]; then
    "$VENV_PATH/bin/python" -m pip install -r requirements.txt
fi


exec "$VENV_PATH/bin/python" zen.py