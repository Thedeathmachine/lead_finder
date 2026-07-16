#!/bin/bash
# Headless launcher for Termux:Shortcut
cd ~/lead_finder_proto_copy
# Kill existing zombies
fuser -k 8550/tcp 8080/tcp > /dev/null 2>&1
# Wake lock to prevent Snapdragon from sleeping
termux-wake-lock
# Start the system
python main.py
