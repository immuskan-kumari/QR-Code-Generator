# UPI QR Code Generator

A simple Python script that takes a user's UPI ID and automatically generates scan-and-pay QR codes compatible with major Indian payment apps like PhonePe, Paytm, and Google Pay.

## Features
* **Dynamic Input:** Generates QR codes based on user-provided UPI IDs.
* **Multi-App Compatibility:** Formats URLs using the standard UPI deep-linking spec supported by major payment applications.
* **Instant Preview:** Automatically launches and displays the generated QR codes on your screen.

## Prerequisites

Before running the script, make sure you have Python installed along with the required `qrcode` library and its image processing dependencies (`Pillow`).

You can install them via pip:

```bash
pip install qrcode[pil]
