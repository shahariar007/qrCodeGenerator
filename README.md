# QR API

FastAPI-based QR Code Generator Service packaged as a Debian package.

## Features

* FastAPI-powered QR code generation API
* Systemd service integration
* Automatic service startup after installation
* Debian package (.deb) distribution
* Easy deployment on Ubuntu/Debian systems

## Requirements

* Ubuntu 22.04+ / Debian 12+
* Systemd
* Internet connection during installation (for Python package dependencies)

## Installation

Download the latest release:

```bash
wget https://github.com/shahariar007/qrCodeGenerator/releases/download/1.0.8/qr-api.deb
```

Install the package:

```bash
sudo apt install ./qr-api.deb
```

Verify service status:

```bash
systemctl status qr-api
```

Expected output:

```text
Active: active (running)
```

## API Usage

Generate a QR code:

```http
http://SERVER_IP:9001/qr?text=Hello
```

Example:

```http
http://127.0.0.1:9001/qr?text=Hello%20World
```

Using curl:

```bash
curl "http://127.0.0.1:9001/qr?text=Hello"
```

## Service Management

Check status:

```bash
systemctl status qr-api
```

Restart service:

```bash
sudo systemctl restart qr-api
```

Stop service:

```bash
sudo systemctl stop qr-api
```

Start service:

```bash
sudo systemctl start qr-api
```

Enable auto-start on boot:

```bash
sudo systemctl enable qr-api
```

## Package Upgrade

Install a newer version:

```bash
sudo apt install ./qr-api.deb
```

Verify installed version:

```bash
dpkg -s qr-api | grep Version
```

## Uninstall

Remove package:

```bash
sudo apt remove qr-api
```

Remove package and configuration:

```bash
sudo apt purge qr-api
```

## Build Package

```bash
sed -i 's/\r$//' DEBIAN/control
sed -i 's/\r$//' DEBIAN/postinst
sed -i 's/\r$//' opt/qr-api/server.sh

dpkg-deb --build --root-owner-group qr-api
```

## Project Structure

```text
qr-api/
├── DEBIAN/
│   ├── control
│   └── postinst
├── etc/
│   └── systemd/
│       └── system/
│           └── qr-api.service
└── opt/
    └── qr-api/
        ├── main.py
        ├── requirements.txt
        └── server.sh
```

## License

MIT License

