#!/bin/bash
set -e
apt-get update
apt-get install -y docker.io docker-compose-plugin
cd /opt
# Expect docker-compose.yml and images to be prepared via CI/CD