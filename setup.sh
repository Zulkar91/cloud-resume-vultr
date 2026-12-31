#!/usr/bin/env bash
set -euo pipefail

sudo apt update
sudo apt install -y nginx certbot python3-certbot-nginx docker.io docker-compose-v2

sudo systemctl enable --now docker nginx
sudo cp nginx/resume.conf /etc/nginx/sites-available/resume
sudo ln -sf /etc/nginx/sites-available/resume /etc/nginx/sites-enabled/resume
sudo rm -f /etc/nginx/sites-enabled/default

sudo nginx -t
sudo systemctl reload nginx

echo "Setup complete."
echo "1. Replace your-domain.example in /etc/nginx/sites-available/resume"
echo "2. Log in to Vultr Container Registry and start both containers:"
echo "   docker login ewr.vultrcr.com"
echo "   docker compose pull && docker compose up -d"
echo "3. Enable HTTPS:"
echo "   sudo certbot --nginx -d your-domain.example"
