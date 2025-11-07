# User Login Restriction by IP - Installation Guide

## Module Information
- **Technical Name**: `user_login_restriction_by_ip`
- **Display Name**: IP Access Restriction - Whitelist Users
- **Version**: 18.0.1.0.0
- **Author**: The Light EG
- **Price**: $10.00 USD

## Installation Steps

### Method 1: Via Odoo Apps Store (Recommended)
1. Go to Odoo Apps Store
2. Search for "IP Access Restriction"
3. Click "Buy" and complete payment ($10 USD)
4. The module will be automatically installed

### Method 2: Manual Installation
1. Download or copy the `user_login_restriction_by_ip` folder
2. Place it in your Odoo addons directory
   ```bash
   cp -r user_login_restriction_by_ip /path/to/odoo/addons/
   ```
3. Restart Odoo server
   ```bash
   sudo systemctl restart odoo
   # or
   ./odoo-bin -c odoo.conf --stop-after-init
   ```
4. Update Apps List:
   - Go to Apps menu
   - Click "Update Apps List"
   - Search for "IP Access Restriction"
   - Click "Install"

## Configuration

### Step 1: Enable IP Restriction for a User
1. Go to **Settings → Users & Companies → Users**
2. Select the user you want to restrict
3. Open the **"🔒 Allowed IP Addresses"** tab
4. Click **"Add a line"**

### Step 2: Add Allowed IP Addresses
1. Enter the IP address (e.g., `192.168.1.100`)
2. Add multiple IPs if needed (one per line)
3. Click **Save**

### Step 3: Test the Restriction
1. Try logging in with the user from an allowed IP → Should succeed ✅
2. Try logging in from a different IP → Should be blocked ❌
3. Check server logs for details about login attempts

## Usage Examples

### Example 1: Restrict Admin to Office IP Only
```
User: admin@company.com
Allowed IPs:
- 203.0.113.10 (Office)
```

### Example 2: Remote Employee with Multiple Locations
```
User: john@company.com
Allowed IPs:
- 192.168.1.100 (Home)
- 203.0.113.25 (Office)
- 10.0.0.50 (VPN)
```

### Example 3: No Restrictions (Login from Anywhere)
```
User: sales@company.com
Allowed IPs: (empty list)
```

## Features

✅ **IP Whitelisting**: Allow login only from specific IPs
✅ **Real-time Validation**: Check IP during login and session
✅ **Multiple IPs**: Support multiple IPs per user
✅ **Automatic Logout**: If IP changes during session
✅ **Session Monitoring**: Checks every 5 minutes
✅ **User Activity**: Validates on mouse/keyboard activity
✅ **Comprehensive Logging**: All attempts logged
✅ **Easy Management**: Simple UI in user form

## Security Notes

⚠️ **Important Security Considerations**:
1. Always test IP restrictions before applying to admin users
2. Keep a backup admin account without IP restrictions
3. Make sure you know your current IP before adding restrictions
4. Use with HTTPS for maximum security
5. Combine with strong passwords and 2FA

## Troubleshooting

### Problem: User cannot login even from correct IP
**Solution**:
- Check if user is behind a proxy or load balancer
- Check the IP in Odoo logs to see what IP Odoo receives
- May need to configure proxy mode in Odoo

### Problem: User gets logged out randomly
**Solution**:
- User's IP might be changing (dynamic IP from ISP)
- Add all possible IPs or use static IP

### Problem: IP restriction not working
**Solution**:
- Make sure module is installed and updated
- Check browser console for JavaScript errors
- Check Odoo server logs for errors
- Restart Odoo server

## Uninstallation

1. Go to **Apps**
2. Search for "IP Access Restriction"
3. Click **Uninstall**
4. All IP restriction data will be removed
5. Users will be able to login from any IP again

## Support

📧 **Email**: info@thelight-eg.com
🌐 **Website**: https://thelight.odoo.com
📞 **Professional Support**: Available for all customers

## License

This module is licensed under **AGPL-3**
Copyright (C) 2025 The Light EG

---

**Module Ready for Production** ✅
**Tested on Odoo 18.0** ✅
**Professional Support Available** ✅
