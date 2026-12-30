<img src="assets/icon.svg" width="64" height="64" alt="">

# OpenIntel - Advanced OSINT Toolkit

A comprehensive, modular toolkit for Open Source Intelligence gathering, metadata analysis, 
digital footprint investigation, and digital forensics.

**🌐 Website**: https://github.com/your-repo/openintel  
**📦 Version**: 2.0.0  
**🐧 Platform**: Linux-compatible (Kali Linux, Ubuntu, Debian, Arch, Parrot OS)  
**💻 Also works**: Windows, macOS via Python 3  

---

## ⚠️ LEGAL & ETHICAL NOTICE

This tool is for **educational and authorized testing only**. Do not use against 
systems or individuals without proper authorization. Unauthorized scanning of 
networks or devices may violate local, state, or federal laws.

Use only for:
- Security research and education
- Authorized penetration testing
- Your own systems and devices
- CTF (Capture The Flag) challenges

---

## 📦 Installation

### On Kali Linux / Debian/Ubuntu:

```bash
# Clone or copy the project
git clone https://github.com/your-username/openintel.git
cd openintel

# Install dependencies
pip3 install pillow  # For image EXIF extraction

# Or install all requirements at once
pip3 install -r requirements.txt
```

### On Other Linux Distributions:

```bash
# Arch Linux
yarn pacman -S python-pillow

# Fedora
dnf install python3-pillow

# Generic (using pip)
pip3 install pillow
```

### Windows / macOS:

```bash
pip3 install pillow
```

---

## 🛠️ Available Commands

OpenIntel provides 10 powerful OSINT modules:

### 1. **IP Intelligence** (`ip`)
- Get hostname and basic info for any IP address
- Determine public IP address
- Basic WHOIS lookup

```bash
python -m cyber_tool.main ip 8.8.8.8
```

### 2. **Phone Number Analysis** (`phone`)
- Validate phone number format
- Detect country codes (US, UK, India, etc.)
- Basic phone number info

```bash
python -m cyber_tool.main phone +1234567890
```

### 3. **Image EXIF Extraction** (`image`) 🆕
- Extract EXIF metadata from images
- **Find location from photos** via GPS coordinates
- Camera make/model information
- Capture date/time
- Other EXIF data

```bash
python -m cyber_tool.main image photo.jpg
# Or: python -m cyber_tool.main image /path/to/image.png
```

**Photo Location Example:**
```
📍 GPS Coordinates: 37.7749, -122.4194
   (Google Maps: https://maps.google.com/?q=37.7749,-122.4194)
📅 Capture Time: 2024:01:15 14:30:22
📷 Camera: Apple iPhone 13 Pro
```

### 4. **Email Platform Tracking** (`email`)
- Email validation and format analysis
- Gmail/Google domain detection
- Platform detection (Yahoo, Outlook, ProtonMail, etc.)
- Checks for plus aliasing, dots, underscores, hyphens

```bash
python -m cyber_tool.main email user@gmail.com
```

### 5. **Phone Platform Detection** (`phone-platform`)
- Carrier/region detection based on number patterns
- Validates phone number format
- Identifies regional numbering plans

```bash
python -m cyber_tool.main phone-platform +14155552671
```

### 6. **IP Location** (`loc-ip`)
- Geolocation of IP addresses
- City, region, country detection
- ISP/organization identification

```bash
python -m cyber_tool.main loc-ip 8.8.8.8
```

### 7. **Phone Location** (`loc-phone`)
- Country-level location for phone numbers

```bash
python -m cyber_tool.main loc-phone +442079460958
```

### 8. **Network Port Scanning** (`network`)
- Parallel port scanning (TCP connect scan)
- Configurable port range, worker threads, and timeout
- Detect open ports on target host

```bash
python -m cyber_tool.main network example.com 1 100
```

### 9. **Metadata Analysis** (`metadata`)
- File system metadata (size, timestamps, permissions)
- JSON structure analysis (keys, timestamp detection)
- Basic text data analysis

```bash
python -m cyber_tool.main metadata myfile.txt
# Or: python -m cyber_tool.main metadata -d '{"name":"test","date":"2024"}'
```

### 10. **Gmail/Email Analysis** (`gmail`)
- Comprehensive email analysis (covered by `email` command)
- Included for backward compatibility

---

## 📁 Project Structure

```
openintel/
├── README.md              # This file
├── assets/
│   └── icon.svg           # Project icon
├── cyber_tool/
│   ├── __init__.py        # Package init & version
│   ├── main.py            # CLI entry point
│   ├── ip_scanner.py      # IP information & WHOIS
│   ├── phone_scanner.py   # Phone number validation
│   ├── location_finder.py # IP/phone location lookup
│   ├── gmail_scanner.py   # Email/Gmail analysis
│   ├── metadata_analyzer.py # File & JSON metadata
│   ├── network_scanner.py # Port scanning
│   ├── image_extractor.py # **NEW: Image EXIF/GPS extraction**
│   └── openintel.py       # Module metadata
└── requirements.txt       # Dependencies list
```

---

## 💡 Usage Examples

### **Finding Location from a Photo**

```bash
# Analyze an image for EXIF data and GPS location
python -m cyber_tool.main image vacation.jpg

# Output might show:
# 📍 GPS Coordinates: 34.0522, -118.2437
#   (Google Maps: https://maps.google.com/?q=34.0522,-118.2437)
# 📅 Capture Time: 2024:06:15 10:30:00
# 📷 Camera: Samsung SM-G991U
```

### **Tracking Email Platform**

```bash
# Analyze an email address for platform and format
python -m cyber_tool.main email john.doe@gmail.com

# Output:
# 📧 Email Platform Analysis: john.doe@gmail.com
#   Valid: ✅
#   Domain: gmail.com
#   Username: john.doe
#   Is Gmail/Google: True
#   Platform: Google Workspace / Gmail
#   Format Details:
#      Has dot (.): True
#      Has + aliasing: False
```

### **Phone Number Carrier Detection**

```bash
# Detect carrier and region for a phone number
python -m cyber_tool.main phone-platform +14155552671

# Output:
# 📱 Phone Platform Analysis: +14155552671
#   Valid: True
#   Digits (cleaned): 14155552671
#   Country/Region: US/Canada
#   Detected Platforms:
#      📞 North American Numbering Plan (US/Canada)
```

### **Full OSINT Investigation**

```bash
# Investigate a suspicious email
python -m cyber_tool.main email suspect@yahoo.com

# Investigate an image found online
python -m cyber_tool.main image suspicious.jpg

# Check IP intelligence
python -m cyber_tool.main ip 1.2.3.4

# Scan common ports
python -m cyber_tool.main network target.com 1 1000
```

---

## 🐧 Kali Linux Specific Notes

### Running on Kali Linux:

OpenIntel is fully compatible with Kali Linux. Since Kali is based on Debian Testing, 
installation is straightforward:

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip if not present
sudo apt install python3 python3-pip -y

# Install OpenIntel dependencies
pip3 install pillow

# Run OpenIntel
python3 -m cyber_tool.main --help
```

### Kali Linux Persistence:

For persistent access on Kali, you can:

1. **Add to PATH**: `export PATH=$PATH:/path/to/openintel`
2. **Create alias**: `alias openintel='python3 /path/to/cyber_tool/main.py'`
3. **Create desktop shortcut**: Right-click → Create Launcher → 
   Command: `python3 /path/to/cyber_tool/main.py`
4. **Add to startup**: Add to `/etc/xdg/lxsession/Lightweight/autostart`

### Kali Linux Terminal Tips:

- OpenIntel works best in the Kali Linux terminal
- Use `tab` completion for file paths
- Pipe output: `python -m cyber_tool.main image photo.jpg | grep GPS`
- Combine with other Linux tools: `cat image.jpg | python -m cyber_tool.main image -`

---

## 🔧 Requirements

### Python Dependencies (install with pip3):

```bash
pip3 install pillow        # PIL/Pillow - Image EXIF extraction
# The following modules work without extra install:
# - IP scanning (built-in socket)
# - Phone validation (built-in re)
# - Email analysis (built-in re, json)
# - File metadata (built-in os)
# - JSON analysis (built-in json)
# - Port scanning (built-in socket, concurrent.futures)
```

### System Dependencies (Kali/Debian):

```bash
sudo apt install python3-full  # Complete Python standard library
```

---

## 📸 How Image EXIF Location Extraction Works

When photos are taken with smartphones or digital cameras, they often embed 
EXIF (Exchangeable Image File Format) data that may include:

1. **GPS Coordinates** - Latitude and longitude of where the photo was taken
2. **Timestamp** - Date and time the photo was captured
3. **Camera Make/Model** - Device information
4. **Image Settings** - Aperture, shutter speed, ISO, etc.

OpenIntel's `image` command extracts this data and:

- Parses GPS coordinates from EXIF IFD (Image File Directory)
- Converts GPS coordinates from EXIF format to decimal degrees
- Provides Google Maps links for easy visualization
- Shows camera information for forensic analysis
- Handles various image formats (JPEG, TIFF, etc.)

**Important**: Not all photos have GPS data. This depends on whether:
- The device had GPS enabled
- The photo app saved location data
- The format supports EXIF GPS tags

---

## 📞 Phone Number Format Support

OpenIntel supports phone number analysis with various formats:

| Format Example | Description |
|---------------|-------------|
| `+14155552671` | E.164 international format (recommended) |
| `14155552671` | US/Canada without country code |
| `+442079460958` | UK format |
| `+919876543210` | India format |
| `(415) 555-2671` | US format with parentheses |

The tool automatically normalizes numbers by removing non-digit characters 
(except the leading + for country code detection).

---

## 🛡️ Privacy & Data Protection

### What OpenIntel Does NOT Do:

- ✅ Does not collect personal data without input
- ✅ Does not make external API calls by default (except IP lookup)
- ✅ All analysis is done on provided input only
- ✅ No persistent data collection

### What You Should Know:

- ⚠️ Photos with GPS data can reveal exact locations
- ⚠️ Email domains can indicate services used
- ⚠️ Phone numbers can indicate geographic regions
- ⚠️ Always handle personal data responsibly

---

## 📜 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2024 DeepAI Code

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🆘 Need Help?

- **Documentation**: Check the README and command `python -m cyber_tool.main --help`
- **Issues**: Report bugs at the project's GitHub repository
- **Python Errors**: Ensure Python 3.8+ and pillow are installed
- **Kali Specific**: Use `sudo apt install python3-pillow` if pip fails

---

**🛡️ OpenIntel - Intelligence for the Authorized**

*Built with ⚫️ by DeepAI Code - Linux-first OSINT methodology*