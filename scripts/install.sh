#!/bin/bash

echo "Updating system..."
sudo apt update && sudo apt upgrade -y

echo "Installing Mininet..."
sudo apt install mininet -y

echo "Installing iperf..."
sudo apt install iperf -y

echo "Done!"
