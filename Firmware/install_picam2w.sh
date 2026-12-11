#!/usr/bin/env bash
set -euo pipefail

PI_USER="pi"
PI_HOME="/home/pi"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALL_LOG="/var/log/picam2w-install.log"

APT_PACKAGES=(python3-pil python3-gpiozero python3-spidev python3-flask python3-picamera2 fonts-dejavu-core git)
PROJECT_FILES=(camera_main.py web_server.py log_setup.py)
SERVICE_FILES=(picam2w.service picam2w-web.service)

log() { echo -e "\e[32m>> $*\e[0m"; }
err() { echo -e "\e[31m!! $*\e[0m" >&2; }

check_requirements() {
  if [[ $EUID -ne 0 ]]; then
    err "Please run this script with sudo."
    exit 1
  fi

  if ! id "$PI_USER" &>/dev/null; then
    err "The user '$PI_USER' does not exist."
    exit 1
  fi

  for file in "${PROJECT_FILES[@]}" "${SERVICE_FILES[@]}"; do
    if [[ ! -f "$SCRIPT_DIR/$file" ]]; then
      err "Missing $file. Keep all PiCam2W files in the same folder as this script."
      exit 1
    fi
  done
}

get_config_file() {
  if [[ -f /boot/firmware/config.txt ]]; then
    echo /boot/firmware/config.txt
  elif [[ -f /boot/config.txt ]]; then
    echo /boot/config.txt
  else
    err "Could not find config.txt"
    exit 1
  fi
}

install_packages() {
  log "Installing packages..."
  apt-get update
  DEBIAN_FRONTEND=noninteractive apt-get install -y "${APT_PACKAGES[@]}"

  if ! python3 -c "import RPi.GPIO" &>/dev/null; then
    DEBIAN_FRONTEND=noninteractive apt-get install -y python3-rpi.gpio
  fi
}

install_display_driver() {
  log "Downloading the Waveshare display driver..."
  local temp_dir
  temp_dir=$(mktemp -d)

  git clone --quiet --depth 1 --filter=blob:none --sparse https://github.com/waveshare/e-Paper.git "$temp_dir/e-Paper"
  git -C "$temp_dir/e-Paper" sparse-checkout set RaspberryPi_JetsonNano/python/lib/waveshare_epd

  rm -rf "$PI_HOME/waveshare_epd"
  cp -r "$temp_dir/e-Paper/RaspberryPi_JetsonNano/python/lib/waveshare_epd" "$PI_HOME/waveshare_epd"
  rm -rf "$temp_dir"

  sed -i 's/PWR_PIN  = 18/PWR_PIN  = 27/' "$PI_HOME/waveshare_epd/epdconfig.py"
  chown -R "$PI_USER:$PI_USER" "$PI_HOME/waveshare_epd"
  log "Display driver installed (its unused power pin moved from GPIO18 to GPIO27 so the button works)"
}

enable_spi() {
  log "Turning on SPI..."
  if command -v raspi-config &>/dev/null; then
    raspi-config nonint do_spi 0
  else
    local config_file
    config_file=$(get_config_file)
    if grep -q '^dtparam=spi=on' "$config_file"; then
      log "SPI was already on"
    else
      echo "dtparam=spi=on" >> "$config_file"
    fi
  fi
}

enable_camera() {
  log "Checking camera setting..."
  local config_file
  config_file=$(get_config_file)
  if grep -q '^camera_auto_detect=' "$config_file"; then
    sed -i 's/^camera_auto_detect=.*/camera_auto_detect=1/' "$config_file"
  else
    echo "camera_auto_detect=1" >> "$config_file"
  fi
}

install_project() {
  log "Copying PiCam2W files..."
  mkdir -p "$PI_HOME/photos"
  touch "$PI_HOME/picam2w.log"

  for file in "${PROJECT_FILES[@]}"; do
    install -o "$PI_USER" -g "$PI_USER" -m 644 "$SCRIPT_DIR/$file" "$PI_HOME/$file"
  done

  chown "$PI_USER:$PI_USER" "$PI_HOME/photos" "$PI_HOME/picam2w.log"

  for file in "${SERVICE_FILES[@]}"; do
    install -m 644 "$SCRIPT_DIR/$file" "/etc/systemd/system/$file"
  done
}

check_install() {
  log "Checking Python modules..."
  cd "$PI_HOME"
  local failed=0
  for module in "picamera2" "gpiozero" "flask" "PIL" "waveshare_epd.epd4in2"; do
    if sudo -u "$PI_USER" python3 -c "import $module" &>/dev/null; then
      log "$module: OK"
    else
      err "$module: failed to import"
      failed=1
    fi
  done
  if [[ $failed -eq 1 ]]; then
    err "Some modules failed. The display module only loads once SPI is on, so it may work after a reboot."
  fi
}

start_services() {
  log "Starting services..."
  systemctl daemon-reload
  systemctl enable picam2w.service picam2w-web.service
  systemctl restart picam2w-web.service
  systemctl restart picam2w.service || true
}

main() {
  check_requirements
  exec > >(tee "$INSTALL_LOG") 2>&1
  log "PiCam2W install started at $(date)"

  install_packages
  install_display_driver
  enable_spi
  enable_camera
  install_project
  check_install
  start_services

  log "Install finished."
  log "Open the photo page at: http://$(hostname -I | awk '{print $1}')"
  log "Camera log: $PI_HOME/picam2w.log"

  local answer="n"
  read -rp "Reboot now so SPI and the camera are fully active? [y/N] " answer || answer="n"
  if [[ "${answer,,}" == y* ]]; then
    reboot
  else
    log "Please reboot before using the camera: sudo reboot"
  fi
}

main "$@"
