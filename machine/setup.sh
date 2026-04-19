#!/bin/bash

echo "[+] Updating system..."
# [PRE-INSTALLED] package index update
# sudo apt-get update -y

echo "[+] Installing dependencies..."
# [PRE-INSTALLED] docker.io docker-compose curl git
# sudo apt-get install -y \
#     docker.io \
#     docker-compose \
#     curl \
#     git

echo "[+] Enabling Docker..."
sudo systemctl enable docker
sudo systemctl start docker

echo "[+] Adding current user to docker group..."
sudo usermod -aG docker $USER

echo "[+] Verifying Docker..."
sudo docker --version

echo "[+] Pulling base images (for faster startup)..."
# [PRE-INSTALLED] python:3.8-slim-buster pulled in snapshot
# sudo docker pull python:3.8-slim-buster

echo "[+] Setup complete. You may need to relogin for docker group changes."

echo "[+] Done \u2705"
