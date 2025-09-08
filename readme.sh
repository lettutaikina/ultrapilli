### SETUP ###

#1. move files to rasp
#2. sudo raspi-config > interface options > I2C > enabled
#3. sudo reboot
#4. sudo apt update
#5. sudo apt install python3-venv libportaudio2 libportaudiocpp0 portaudio19-dev
#6. python3 -m venv blinka-env
#7. source ~/blinka-env/bin/activate
#8. pip install adafruit-blinka RPi.GPIO adafruit-circuitpython-ssd1306 numpy sounddevice Pillow pygame

### Auto startup config ###
#1. sudo nano /etc/systemd/system/clock.service > add stuff from clock-startup-config
#2. sudo nano /etc/systemd/system/pelikello.service > add stuff from pelikello-startup-config
#3. sudo raspi-config > System Options > Auto Login > Desktop Autologin
#4. sudo systemctl daemon-reload > sudo systemctl enable pelikello.service > sudo systemctl enable clock.service


### CURRENT TODO AND NEEDS TO BE FIXED STUFF ###
# dividing functions for readability
# make audio_callback to make sense
# fix clock.py to show real time (same as in oled)
# debounce for rotory and buttons
# fix clock.py auto startup