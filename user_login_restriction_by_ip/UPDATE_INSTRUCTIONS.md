# Update Instructions - IP Restriction Error Messages

## What Was Fixed

The module now displays clear error messages when login is blocked due to IP restrictions.

### Before:
- No error message shown
- User sees login page refresh only
- Confusing experience

### After:
- Clear error message with:
  - 🚫 "Access Denied!" header
  - Your current IP address
  - ✅ List of allowed IP addresses
  - Instructions to contact administrator

## How to Update

### Method 1: Restart Odoo (Recommended)
```bash
# Stop Odoo
sudo systemctl stop odoo

# Start Odoo
sudo systemctl start odoo
```

### Method 2: Update Module via Command Line
```bash
cd /path/to/odoo

./odoo-bin -u user_login_restriction_by_ip -d your_database_name --stop-after-init
```

### Method 3: Update via Odoo Interface
1. Go to **Apps** menu
2. Remove "Apps" filter
3. Search for "User Login Restriction"
4. Click **Upgrade**
5. Restart Odoo server

## Testing the Fix

### Test 1: Block Access with Clear Message

1. **Login to Odoo** as admin
2. **Go to Settings → Users**
3. **Select a test user** (not admin!)
4. **Add wrong IP**:
   - Open "Allowed IP Addresses" tab
   - Add IP: `192.168.1.99` (wrong IP)
   - Save

5. **Logout and try to login** with test user

6. **Expected Result**: You should see this error:
   ```
   🚫 Access Denied!

   Your IP address (127.0.0.1) is not authorized to access this account.

   ✅ Allowed IP addresses: 192.168.1.99

   Please contact your system administrator if you need access from this location.
   ```

### Test 2: Correct IP Should Work

1. **Get your current IP**:
   ```bash
   curl ifconfig.me
   ```

2. **Update the user**:
   - Delete wrong IP (192.168.1.99)
   - Add your real IP (e.g., 127.0.0.1 for localhost)
   - Save

3. **Try login again** → Should work! ✅

## Troubleshooting

### Problem: Still no error message after update

**Solution 1: Clear browser cache**
```
- Chrome: Ctrl+Shift+Delete
- Firefox: Ctrl+Shift+Delete
- Or use Incognito/Private mode
```

**Solution 2: Restart Odoo completely**
```bash
sudo systemctl restart odoo

# Or if using manual start:
pkill -f odoo-bin
./odoo-bin -c odoo.conf
```

**Solution 3: Check if module is actually updated**
```bash
# Check module version in database
psql -U odoo -d your_database -c "SELECT name, latest_version FROM ir_module_module WHERE name = 'user_login_restriction_by_ip';"
```

### Problem: Getting "500 Internal Server Error"

**Check Odoo logs**:
```bash
sudo tail -f /var/log/odoo/odoo-server.log
```

Look for errors related to:
- Import errors
- Syntax errors
- Permission errors

**Common fix**: Restart Odoo after update

### Problem: Module won't update

**Force update**:
```bash
# 1. Stop Odoo
sudo systemctl stop odoo

# 2. Update module with force
./odoo-bin -u user_login_restriction_by_ip -d your_database --stop-after-init

# 3. Start Odoo
sudo systemctl start odoo
```

## Verify Update is Working

### Check 1: Look at login page source
When you try to login with wrong IP and get blocked, you should see the error message in the page.

### Check 2: Check Odoo logs
```bash
tail -f /var/log/odoo/odoo-server.log | grep "ACCESS DENIED"
```

You should see:
```
WARNING ... ACCESS DENIED - User: test@company.com | IP: 127.0.0.1 not in allowed list: ['192.168.1.99']
```

### Check 3: Check session handling
The error message should appear in the session and then on the login page.

## What Changed in the Code

### 1. `controllers/main.py`
- Added `WebLoginInherit` class
- Overrides `web_login` method
- Reads error from session and displays it

### 2. `models/allowed_ips.py`
- Stores error message in session: `request.session['ip_restriction_error']`
- Formats message with emojis and clear structure
- Shows current IP and allowed IPs

## File Locations

```
user_login_restriction_by_ip/
├── controllers/
│   └── main.py          ← Updated! Added WebLoginInherit
├── models/
│   └── allowed_ips.py   ← Updated! Added session error storage
└── ...
```

## Support

If you still have issues after following all steps:

📧 **Email**: info@thelight-eg.com
🌐 **Website**: https://thelight.odoo.com

**Please provide**:
- Odoo version
- Module version
- Error logs
- Screenshot of the issue

---

**The Light EG - Professional Odoo Solutions**
**Module Version: 18.0.1.0.0**
