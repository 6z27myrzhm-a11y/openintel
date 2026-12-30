#!/usr/bin/env python3
"""OpenIntel - Advanced OSINT Toolkit - Main Entry Point"""

import sys
import os
import argparse
import platform

# Add the tool directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cyber_tool.ip_scanner import IPScanner
from cyber_tool.phone_scanner import PhoneScanner
from cyber_tool.location_finder import LocationFinder
from cyber_tool.gmail_scanner import GmailScanner
from cyber_tool.metadata_analyzer import MetadataAnalyzer
from cyber_tool.network_scanner import NetworkScanner
from cyber_tool import openintel

# Import image extraction module
try:
    from cyber_tool import image_extractor
    IMAGE_AVAILABLE = True
except ImportError:
    IMAGE_AVAILABLE = False


def print_banner():
    """Print the OpenIntel application banner."""
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║                                                                     ║
    ║   🔬  OPENINTEL - ADVANCED OSINT TOOLKIT                            ║
    ║   Version: 2.0.0                                                     ║
    ║   Platform: Linux-compatible (Kali, Ubuntu, Arch, etc.)            ║
    ║                                                                     ║
    ║   Features: IP, Phone, Image, Email, Metadata, Network              ║
    ║                                                                     ║
    ║   ⚠️  FOR AUTHORIZED USE ONLY                                       ║
    ║                                                                     ║
    ╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    # Show platform info
    system = platform.system()
    print(f"   System: {system}")


def cmd_ip_info(args):
    """Handle IP information command"""
    scanner = IPScanner()
    
    if args.ip:
        ip = args.ip
    else:
        ip = IPScanner.get_public_ip()
        if not ip:
            print("❌ Could not determine public IP")
            return
    
    print(f"\n🔍 IP Information for: {ip}")
    info = scanner.get_host_info(ip)
    print(f"   IP: {info['ip']}")
    print(f"   Hostname: {info['hostname']}")
    
    # Try WHOIS-like info
    whois = scanner.whois_lookup(ip)
    if 'Whois' in whois or '%' in whois[:20]:
        print(f"   WHOIS: {whois[:200]}...")


def cmd_phone_analyze(args):
    """Handle phone analysis command"""
    scanner = PhoneScanner()
    result = scanner.basic_info(args.phone)
    
    print(f"\n📞 Phone Number Analysis: {args.phone}")
    print(f"   Valid: {result['valid']}")
    print(f"   Digits: {result['digits']}")
    print(f"   Country: {result['country_code']}")


def cmd_location_ip(args):
    """Handle IP location command"""
    finder = LocationFinder()
    result = finder.get_ip_location(args.ip)
    
    print(f"\n📍 IP Location: {result['ip']}")
    if result['success']:
        print(f"   City: {result['city']}")
        print(f"   Region: {result['region']} ({result['region_code']})")
        print(f"   Country: {result['country']} ({result['country_code']})")
        if result.get('latitude'):
            print(f"   Coordinates: {result['latitude']}, {result['longitude']}")
        print(f"   ISP: {result['isp']}")
    else:
        print(f"   Error: {result.get('error', 'Unknown')}")


def cmd_location_phone(args):
    """Handle phone location command"""
    finder = LocationFinder()
    result = finder.get_phone_location(args.phone)
    
    print(f"\n📍 Phone Location Info: {args.phone}")
    print(f"   Country: {result['country']}")
    print(f"   Valid: {result['valid']}")


def cmd_gmail_check(args):
    """Handle Gmail check command"""
    scanner = GmailScanner()
    validation = scanner.validate_email(args.email)
    
    print(f"\n📧 Gmail Analysis: {args.email}")
    print(f"   Valid: {validation['valid']}")
    print(f"   Domain: {validation['domain']}")
    print(f"   Username: {validation['username']}")
    print(f"   Is Gmail: {validation['is_gmail']}")
    
    # Format checks
    format_check = scanner.check_gmail_format(args.email)
    if format_check.get('gmail_checks'):
        checks = format_check['gmail_checks']
        print(f"   Has dot: {checks.get('has_dot')}")
        print(f"   Has + aliasing: {checks.get('has_plus')}")


def cmd_network_scan(args):
    """Handle network scan command"""
    scanner = NetworkScanner()
    
    print(f"\n🌐 Scanning {args.host} ports {args.port_range[0]}-{args.port_range[1]}")
    open_ports = scanner.scan_host_ports(
        args.host, 
        port_range=args.port_range,
        max_workers=args.workers,
        timeout=args.timeout
    )
    
    if open_ports:
        print(f"   Open ports: {open_ports}")
    else:
        print("   No open ports found in scanned range")


def cmd_metadata(args):
    """Handle metadata analysis command"""
    analyzer = MetadataAnalyzer()
    
    if args.file:
        result = analyzer.get_file_metadata(args.file)
        if 'error' in result:
            print(f"❌ Error: {result['error']}")
        else:
            print(f"\n📄 File Metadata: {result['filename']}")
            print(f"   Size: {result['size']} bytes")
            print(f"   Created: {result['created']}")
            print(f"   Modified: {result['modified']}")
            print(f"   Permissions: {result['permissions']}")
    elif args.data:
        try:
            # Try to parse as JSON
            import json
            data = json.loads(args.data)
            result = analyzer.get_json_metadata(data)
            if result.get('success'):
                print(f"\n📊 JSON Metadata:")
                print(f"   Keys: {len(result.get('keys', []))}")
                print(f"   Has timestamps: {result.get('has_timestamps')}")
        except json.JSONDecodeError:
            # Basic text analysis
            result = analyzer.basic_analysis(args.data)
            print(f"\n📝 Text Analysis:")
            print(f"   Length: {result.get('length', 'N/A')} chars")


def cmd_image_extract(args):
    """Handle image extraction command - EXIF data and location"""
    if not IMAGE_AVAILABLE:
        print("❌ Image extractor module not available")
        print("   Install PIL: pip install Pillow")
        return
    
    import os
    image_path = args.image
    
    if not os.path.exists(image_path):
        print(f"❌ Image file not found: {image_path}")
        return
    
    print(f"\n🖼️  Image Analysis: {image_path}")
    
    result = image_extractor.extract_exif(image_path)
    
    if not result.get('success', False):
        print(f"   ❌ Exif extraction failed: {result.get('error', 'Unknown error')}")
        return
    
    # Display metadata
    print(f"   📝 Filename: {result.get('filename', 'N/A')}")
    print(f"   💾 File Size: {result.get('file_size', 'N/A')} bytes")
    
    # GPS Location if available
    if 'gps' in result and 'error' not in result.get('gps', {}):
        gps = result['gps']
        print(f"   📍 GPS Coordinates: {gps['latitude']}, {gps['longitude']}")
        print(f"      (Google Maps: https://maps.google.com/?q={gps['latitude']},{gps['longitude']})")
    else:
        print(f"   ⚠️  No GPS coordinates found in EXIF data")
    
    # Timestamp info
    if 'DateTime' in result:
        print(f"   📅 Capture Date/Time: {result['DateTime']}")
    if 'ImageDescription' in result:
        print(f"   📝 Description: {result['ImageDescription']}")
    if 'Make' in result:
        print(f"   📷 Camera Make: {result['Make']}")
    if 'Model' in result:
        print(f"   📸 Camera Model: {result['Model']}")
    
    # Additional EXIF data
    exif_keys = [k for k in result.keys() if k not in 
                ['filename', 'file_size', 'gps', 'DateTime', 'ImageDescription', 'Make', 'Model']]
    if exif_keys:
        print(f"   🔍 Other EXIF data: {', '.join(exif_keys[:5])}...")


def cmd_phone_platform(args):
    """Handle phone platform/carrier detection command"""
    from cyber_tool.phone_scanner import PhoneScanner
    
    scanner = PhoneScanner()
    result = scanner.basic_info(args.phone)
    
    print(f"\n📱 Phone Platform Analysis: {args.phone}")
    print(f"   Valid: {result['valid']}")
    print(f"   Digits (cleaned): {result['digits']}")
    
    if 'country_code' in result:
        print(f"   Country/Region: {result['country_code']}")
    
    # Additional platform detection
    import re
    digits = re.sub(r'\D', '', args.phone)
    
    # Simple platform detection based on number patterns
    carrier_info = []
    if result['valid']:
        if digits.startswith('1') and len(digits) == 11:
            carrier_info.append('📞 North American Numbering Plan (US/Canada)')
        elif digits.startswith('44') and len(digits) >= 10:
            carrier_info.append('📞 UK Mobile/Landline')
        elif digits.startswith('91') and len(digits) >= 10:
            carrier_info.append('📞 India Mobile')
        elif digits.startswith('33') and len(digits) >= 10:
            carrier_info.append('📞 France Mobile')
        elif digits.startswith('49') and len(digits) >= 10:
            carrier_info.append('📞 Germany Mobile')
        elif digits.startswith('81') and len(digits) >= 10:
            carrier_info.append('📞 Japan Mobile')
        elif digits.startswith('55') and len(digits) >= 10:
            carrier_info.append('📞 Brazil Mobile')
        elif digits.startswith('61') and len(digits) >= 10:
            carrier_info.append('📞 Australia Mobile')
    
    if carrier_info:
        print(f"   Detected Platforms:")
        for info in carrier_info:
            print(f"      {info}")
    else:
        print(f"   ⚠️  Could not determine specific carrier/platform")


def cmd_email_platform(args):
    """Handle email platform tracking command"""
    from cyber_tool.gmail_scanner import GmailScanner
    
    scanner = GmailScanner()
    result = scanner.validate_email(args.email)
    
    print(f"\n📧 Email Platform Analysis: {args.email}")
    print(f"   Valid: {result['valid']}")
    print(f"   Domain: {result['domain']}")
    print(f"   Username: {result['username']}")
    print(f"   Is Gmail/Google: {result['is_gmail']}")
    
    # Platform detection
    platform_info = scanner._detect_platform(result['domain'])
    print(f"   Platform: {platform_info}")
    
    # Format analysis
    format_check = scanner.check_gmail_format(args.email)
    if format_check.get('gmail_checks'):
        checks = format_check['gmail_checks']
        print(f"   Format Details:")
        print(f"      Has dot (.): {checks.get('has_dot')}")
        print(f"      Has + aliasing: {checks.get('has_plus')}")
        print(f"      Has underscore (_): {checks.get('has_underscore')}")
        print(f"      Has hyphen (-): {checks.get('has_hyphen')}")
        print(f"      Username length: {checks.get('username_length')} chars")


def main():
    """Main entry point"""
    print_banner()
    
    parser = argparse.ArgumentParser(
        description='Cybersecurity OSINT Tool',
        epilog='Features: IP info, phone analysis, location finding, Gmail checks, metadata, network scanning'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # IP command
    ip_parser = subparsers.add_parser('ip', help='IP information and scanning')
    ip_parser.add_argument('ip', nargs='?', help='IP address to analyze')
    
    # Phone command
    phone_parser = subparsers.add_parser('phone', help='Phone number analysis')
    phone_parser.add_argument('phone', help='Phone number to analyze')
    
    # Location IP command
    loc_ip_parser = subparsers.add_parser('loc-ip', help='IP location lookup')
    loc_ip_parser.add_argument('ip', help='IP address to locate')
    
    # Location phone command
    loc_phone_parser = subparsers.add_parser('loc-phone', help='Phone location info')
    loc_phone_parser.add_argument('phone', help='Phone number for location info')
    
    # Gmail command
    gmail_parser = subparsers.add_parser('gmail', help='Gmail/email analysis')
    gmail_parser.add_argument('email', help='Email address to analyze')
    
    # Network scan command
    net_parser = subparsers.add_parser('network', help='Network port scanning')
    net_parser.add_argument('host', help='Host to scan')
    net_parser.add_argument('port_range', nargs=2, metavar=('START', 'END'), 
                           help='Port range to scan (e.g., 1 100)')
    net_parser.add_argument('-w', '--workers', type=int, default=50, help='Max concurrent scans')
    net_parser.add_argument('-t', '--timeout', type=float, default=1.0, help='Connection timeout in seconds')
    
    # Metadata command
    meta_parser = subparsers.add_parser('metadata', help='File/metadata analysis')
    meta_parser.add_argument('file', nargs='?', help='File to analyze metadata')
    meta_parser.add_argument('-d', '--data', help='JSON data or text to analyze')
    
    # Image extract command
    image_parser = subparsers.add_parser('image', help='Image EXIF/metadata extraction')
    image_parser.add_argument('image', help='Image file to analyze')
    
    # Phone platform command
    phone_platform_parser = subparsers.add_parser('phone-platform', help='Phone platform/carrier detection')
    phone_platform_parser.add_argument('phone', help='Phone number to analyze')
    
    # Email platform command
    email_platform_parser = subparsers.add_parser('email-platform', help='Email platform tracking')
    email_platform_parser.add_argument('email', help='Email address to analyze')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Dispatch to command handlers
    commands = {
        'ip': cmd_ip_info,
        'phone': cmd_phone_analyze,
        'loc-ip': cmd_location_ip,
        'loc-phone': cmd_location_phone,
        'gmail': cmd_gmail_check,
        'network': cmd_network_scan,
        'metadata': cmd_metadata,
        'image': cmd_image_extract,
        'phone-platform': cmd_phone_platform,
        'email-platform': cmd_email_platform,
    }
    
    if args.command in commands:
        try:
            commands[args.command](args)
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()