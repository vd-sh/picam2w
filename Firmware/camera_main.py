#!/usr/bin/env python3

import time
import signal
import shutil
import sys
import importlib
import datetime
from pathlib import Path

from PIL import Image, ImageOps, ImageDraw, ImageFont
from gpiozero import Button, DigitalInputDevice
from picamera2 import Picamera2

from log_setup import get_logger

PHOTO_DIR = Path("/home/pi/photos")

BUTTON_PIN = 18
BATTERY_PIN = 22

DISPLAY_DRIVER = "epd4in2"
DISPLAY_WIDTH = 400
DISPLAY_HEIGHT = 300

MIN_FREE_SPACE = 100 * 1024 * 1024
FONT_FILE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

logger = get_logger("picam2w")
running = True


def stop_running(signal_number, frame):
    global running
    running = False


signal.signal(signal.SIGTERM, stop_running)
signal.signal(signal.SIGINT, stop_running)


def get_font(size):
    try:
        return ImageFont.truetype(FONT_FILE, size)
    except Exception:
        return ImageFont.load_default()


def start_display():
    try:
        driver = importlib.import_module("waveshare_epd." + DISPLAY_DRIVER)
        screen = driver.EPD()
        logger.info("E-paper display ready")
        return screen
    except Exception as error:
        logger.error("E-paper display failed to start: %s", error)
        return None


def show_image(image):
    if screen is None:
        return
    try:
        screen.init()
        screen.display(screen.getbuffer(image))
        screen.sleep()
    except Exception as error:
        logger.error("Could not update the display: %s", error)


def show_message(title, subtitle=""):
    image = Image.new("1", (DISPLAY_WIDTH, DISPLAY_HEIGHT), 255)
    draw = ImageDraw.Draw(image)

    title_font = get_font(40)
    subtitle_font = get_font(20)

    title_box = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_box[2] - title_box[0]
    title_height = title_box[3] - title_box[1]

    if subtitle:
        title_y = 100
    else:
        title_y = (DISPLAY_HEIGHT - title_height) // 2

    draw.text(((DISPLAY_WIDTH - title_width) // 2, title_y), title, font=title_font, fill=0)

    if subtitle:
        subtitle_box = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        subtitle_width = subtitle_box[2] - subtitle_box[0]
        draw.text(((DISPLAY_WIDTH - subtitle_width) // 2, 170), subtitle, font=subtitle_font, fill=0)

    show_image(image)


def show_photo(photo_path):
    try:
        with Image.open(photo_path) as original:
            original.draft("L", (DISPLAY_WIDTH * 2, DISPLAY_HEIGHT * 2))
            gray = original.convert("L")
        gray = ImageOps.fit(gray, (DISPLAY_WIDTH, DISPLAY_HEIGHT), Image.LANCZOS)
        gray = ImageOps.autocontrast(gray)
        show_image(gray.convert("1"))
        logger.info("Photo shown on display")
    except Exception as error:
        logger.error("Could not prepare photo for display: %s", error)


def has_free_space():
    free = shutil.disk_usage(str(PHOTO_DIR)).free
    return free > MIN_FREE_SPACE


def take_photo():
    name = datetime.datetime.now().strftime("photo_%Y%m%d_%H%M%S")
    path = PHOTO_DIR / (name + ".jpg")
    number = 1
    while path.exists():
        path = PHOTO_DIR / (name + "_" + str(number) + ".jpg")
        number += 1
    camera.capture_file(str(path))
    logger.info("Saved %s", path.name)
    return path


def start_camera():
    cam = Picamera2()
    full_size = cam.camera_properties["PixelArraySize"]
    config = cam.create_still_configuration(main={"size": full_size}, display=None)
    cam.configure(config)
    cam.start()
    time.sleep(2)
    logger.info("Camera ready at %sx%s", full_size[0], full_size[1])
    return cam


def shut_down(had_error):
    logger.info("Shutting down")
    if had_error:
        show_message("PiCam2W", "Stopped by an error")
    else:
        show_message("PiCam2W", "Shut down")
    try:
        camera.close()
    except Exception:
        pass
    button.close()
    battery.close()
    logger.info("Shutdown complete")


PHOTO_DIR.mkdir(parents=True, exist_ok=True)
screen = start_display()

try:
    camera = start_camera()
except Exception as error:
    logger.error("Camera failed to start: %s", error)
    show_message("CAMERA ERROR", "Check the cable")
    sys.exit(1)

button = Button(BUTTON_PIN, pull_up=True)
battery = DigitalInputDevice(BATTERY_PIN, pull_up=True)
logger.info("Button and battery pins ready")


def main():
    show_message("PiCam2W", "Ready")
    logger.info("PiCam2W ready, waiting for button press")

    low_battery_count = 0
    battery_warned = False
    last_battery_check = 0

    while running:
        now = time.time()

        if now - last_battery_check >= 5:
            last_battery_check = now
            if battery.value == 0:
                low_battery_count += 1
            else:
                if battery_warned:
                    logger.info("Battery level recovered")
                low_battery_count = 0
                battery_warned = False

            if low_battery_count >= 3 and not battery_warned:
                battery_warned = True
                logger.warning("Battery is low")
                show_message("LOW BATTERY", "Please charge")

        if button.is_pressed:
            time.sleep(0.1)
            if button.is_pressed:
                try:
                    if not has_free_space():
                        logger.warning("Not enough free space")
                        show_message("SD CARD FULL", "Delete some photos")
                    else:
                        photo = take_photo()
                        show_photo(photo)
                except Exception as error:
                    logger.error("Capture failed: %s", error)
                    show_message("ERROR", "Photo not saved")

                while button.is_pressed and running:
                    time.sleep(0.1)

        time.sleep(0.05)


had_error = False
try:
    main()
except Exception as error:
    logger.exception("Unexpected error: %s", error)
    had_error = True

shut_down(had_error)
if had_error:
    sys.exit(1)
