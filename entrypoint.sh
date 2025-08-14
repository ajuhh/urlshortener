#!/bin/bash

# Exit on error
set -e

echo "Starting Django URL Shortener..."

# Apply database migrations
echo "Applying database migrations..."
python manage.py makemigrations --noinput
python manage.py migrate --noinput

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Start the application
echo "Starting server..."
exec "$@"
