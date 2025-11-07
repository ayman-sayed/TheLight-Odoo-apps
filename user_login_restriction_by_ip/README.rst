=====================================
IP Access Restriction - Whitelist Users
=====================================

.. image:: https://img.shields.io/badge/license-AGPL--3-blue.svg
    :target: https://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3

.. image:: https://img.shields.io/badge/Odoo-18.0-purple.svg
    :target: https://www.odoo.com
    :alt: Odoo Version

Secure your Odoo instance by restricting user access based on IP addresses. Perfect for companies requiring strict access control and regulatory compliance.

**Table of Contents**

.. contents::
   :local:

Features
========

🔒 **IP Whitelisting**
  Allow users to login only from specified IP addresses

🔐 **Enhanced Security**
  Prevent unauthorized access from unknown locations

👥 **Per-User Configuration**
  Set different allowed IPs for each user independently

📊 **Real-time Validation**
  IP check happens during login process automatically

🌍 **Multiple IPs Support**
  Add as many IP addresses as needed per user

🚫 **Automatic Blocking**
  Users from non-whitelisted IPs cannot login

📱 **Easy Management**
  Simple interface to add/remove IPs from user form

🔍 **Current IP Display**
  Users can see their current IP address in real-time

⚡ **Lightweight**
  Minimal performance impact on your system

🔄 **Odoo 18 Compatible**
  Fully compatible with latest Odoo version


Use Cases
=========

✓ Restrict admin access to office IP only
✓ Allow remote employees from specific home IPs
✓ Prevent account sharing across different locations
✓ Meet compliance requirements (SOC2, GDPR, HIPAA, PCI-DSS)
✓ Secure access to sensitive financial data
✓ Control access for external consultants and contractors
✓ Prevent brute force attacks from unknown IPs
✓ Audit trail for security compliance


Configuration
=============

After installation, no special configuration is needed. The module is ready to use!

Usage
=====

**Configure Allowed IPs for a User:**

1. Go to ``Settings → Users & Companies → Users``
2. Select the user you want to configure
3. Click on the ``Allowed IPs`` tab
4. Click ``Add a line``
5. Enter the IP address (e.g., ``192.168.1.100``)
6. Click ``Save``

**View Current IP:**

Users can view their current IP address from their user settings page.

**How It Works:**

* If a user has **NO** allowed IPs configured → Can login from **ANY** IP
* If a user has allowed IPs configured → Can **ONLY** login from those IPs
* If login attempt from non-allowed IP → **ACCESS DENIED** message shown

**IP Address Format:**

* IPv4 addresses only (e.g., ``192.168.1.100``)
* Must be valid format (XXX.XXX.XXX.XXX)
* Each number must be between 0-255
* No duplicate IPs allowed per user


Security Considerations
=======================

* IP addresses are validated during login before authentication
* Failed login attempts are logged for audit purposes
* Works seamlessly with Odoo's built-in security features
* No modification to core Odoo files
* Clean uninstall without data loss


Technical Details
=================

**Dependencies:**

* base
* mail
* web

**Models:**

* ``res.users`` - Extended to add allowed_ips field
* ``allowed.ips`` - New model to store allowed IP addresses

**Controllers:**

* ``/get_ip`` - JSON endpoint to get current IP address


Known Issues / Roadmap
======================

**Current Limitations:**

* IPv6 addresses not supported yet (planned for future release)
* IP ranges/CIDR notation not supported yet (planned for future release)

**Future Enhancements:**

* Add support for IPv6 addresses
* Add support for IP ranges (e.g., 192.168.1.0/24)
* Add IP geolocation information
* Add email notifications for blocked login attempts
* Add dashboard for IP access statistics


Bug Tracker
===========

Bugs are tracked on `GitHub Issues <https://github.com/thelighteg/odoo-addons/issues>`_.

In case of trouble, please check there if your issue has already been reported.
If you spotted it first, help us smashing it by providing detailed feedback.


Credits
=======

**Authors:**

* The Light EG

**Contributors:**

* The Light EG Development Team

**Maintainer:**

.. image:: https://thelight.odoo.com/logo.png
   :alt: The Light EG
   :target: https://thelight.odoo.com

This module is maintained by **The Light EG**.

To contribute to this module, please visit https://thelight.odoo.com


Support
=======

For support, please contact us at:

* 📧 Email: info@thelight-eg.com
* 🌐 Website: https://thelight.odoo.com
* 💬 Live Chat: Available on our website

**Professional Services:**

We offer professional Odoo services including:

* Module customization and development
* Odoo implementation and migration
* Training and support
* Performance optimization
* Security audits


License
=======

This module is licensed under AGPL-3.

For more information, please see:
https://www.gnu.org/licenses/agpl-3.0-standalone.html


Changelog
=========

18.0.1.0.0 (2025-01-07)
-----------------------

* Initial release for Odoo 18
* IP whitelisting functionality
* User-specific IP restrictions
* Real-time IP validation
* Current IP display feature
* IP format validation
* Duplicate IP prevention
* Comprehensive logging
