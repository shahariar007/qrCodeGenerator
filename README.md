cp -r /mnt/g/qr-api ~/
cd ~/qr-api
sed -i 's/\r$//' ~/qr-api/DEBIAN/control
sed -i 's/\r$//' ~/qr-api/DEBIAN/postinst
sed -i 's/\r$//' opt/qr-api/server.sh
dpkg-deb --build --root-owner-group ~/qr-api
sudo apt remove --purge python3 python3-venv python3-pip
sudo apt autoremove --purge
sudo rm -rf /opt/qr-api
sudo rm -f /etc/systemd/system/qr-api.service
sudo systemctl daemon-reload
sudo apt install ~/qr-api.deb
systemctl status qr-api
