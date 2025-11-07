# -*- coding: utf-8 -*-
##############################################################################
#
#    The Light EG - Odoo Solutions
#    Copyright (C) 2025 The Light EG (<https://thelight.odoo.com>)
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################

{
    'name': 'IP Access Restriction - Whitelist Users',
    'version': '18.0.1.0.0',
    'category': 'Extra Tools',
    'summary': """Restrict user login by IP address | IP Whitelisting | Security | Access Control""",
    'description': """
        IP-Based Access Restriction for Enhanced Security
        ==================================================

        Secure your Odoo instance by restricting user access based on IP addresses.
        Perfect for companies requiring strict access control and compliance.

        ✨ Key Features:
        ================
        • 🔒 IP Whitelisting: Allow users to login only from specified IP addresses
        • 🔐 Enhanced Security: Prevent unauthorized access from unknown locations
        • 👥 Per-User Configuration: Set different allowed IPs for each user
        • 📊 Real-time Validation: IP check happens during login process
        • 🌍 Support for Multiple IPs: Add multiple allowed IPs per user
        • 🚫 Automatic Blocking: Users from non-whitelisted IPs cannot login
        • 📱 Easy Management: Simple interface to add/remove IPs from user form
        • 🔍 Current IP Display: Users can see their current IP address
        • ⚡ Lightweight: Minimal performance impact
        • 🔄 Odoo 18 Compatible: Fully compatible with latest Odoo version

        💼 Use Cases:
        =============
        ✓ Restrict admin access to office IP only
        ✓ Allow remote employees from specific home IPs
        ✓ Prevent account sharing across locations
        ✓ Meet compliance requirements (SOC2, GDPR, HIPAA)
        ✓ Secure access to sensitive financial data
        ✓ Control access for external consultants

        🎯 How It Works:
        ================
        1. Go to Settings → Users & Companies → Users
        2. Select a user and open "Allowed IPs" tab
        3. Add one or more IP addresses
        4. User can only login from those IPs
        5. If no IPs specified, user can login from anywhere

        🔧 Technical Details:
        =====================
        • Integrates seamlessly with Odoo authentication
        • No modification to core files
        • Uses standard Odoo security mechanisms
        • Clean uninstall without data loss

        📞 Support & Updates:
        =====================
        • Professional support available
        • Regular updates for new Odoo versions
        • Bug fixes and improvements

        ⭐ Perfect for businesses that need:
        ===================================
        → Enhanced security measures
        → Compliance with regulations
        → Control over remote access
        → Protection against unauthorized logins
    """,
    'author': 'The Light EG',
    'company': 'The Light EG',
    'maintainer': 'The Light EG',
    'website': 'https://thelight.odoo.com',
    'support': 'info@thelight-eg.com',
    'license': 'AGPL-3',
    'price': 10.00,
    'currency': 'USD',
    'depends': ['base', 'mail', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/allowed_ips_view.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'user_login_restriction_by_ip/static/src/js/widget.js',
        ],
    },
    'images': [
        'static/description/banner.png',
        'static/description/icon.png',
        'static/description/screenshots/User_config.png',
        'static/description/screenshots/login.png',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'live_test_url': 'https://thelight.odoo.com',
}
