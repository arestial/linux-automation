#!/bin/bash
SCREENSHOT_DIR="$HOME/Pictures/Screenshots"
find "$SCREENSHOT_DIR" -name "*.png" -mtime +30 -delete
echo "$(date): очистка скриншотов выполнено" >> "$HOME/scripts/clean.log"
