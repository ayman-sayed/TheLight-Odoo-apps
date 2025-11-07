# Testing Guide - User Login Restriction by IP

## How to Test IP Restriction

### Step 1: Check Your Current IP Address

First, you need to know your current IP address:

**Method 1: Using Terminal**
```bash
curl ifconfig.me
# or
curl icanhazip.com
```

**Method 2: Using Python**
```python
import requests
print(requests.get('https://api.ipify.org').text)
```

**Method 3: Visit Website**
Go to: https://whatismyipaddress.com/

---

## Test Scenario 1: Add Correct IP (Should Allow Login)

1. **Login to Odoo** with your account
2. **Get your current IP** using one of the methods above
   - Example: Your IP is `203.0.113.50`
3. **Go to Settings → Users & Companies → Users**
4. **Select your user**
5. **Open "🔒 Allowed IP Addresses" tab**
6. **Click "Add a line"** and enter your current IP: `203.0.113.50`
7. **Save**
8. **Logout and try to login again** → ✅ Should work!

---

## Test Scenario 2: Add Wrong IP (Should Block Login)

1. **Login to Odoo** with your account
2. **Go to Settings → Users & Companies → Users**
3. **Select your user**
4. **Open "🔒 Allowed IP Addresses" tab**
5. **Click "Add a line"** and enter a WRONG IP: `192.168.1.99`
6. **Save**
7. **Logout and try to login again**
8. **Expected Result**: ❌ Login should fail with message:
   ```
   Access Denied! Your IP address (203.0.113.50) is not authorized.

   Allowed IP addresses: 192.168.1.99

   Please contact your system administrator if you need access.
   ```

---

## Test Scenario 3: Multiple IPs (Flexible Access)

1. **Login to Odoo**
2. **Go to Settings → Users → Select your user**
3. **Open "🔒 Allowed IP Addresses" tab**
4. **Add multiple IPs**:
   - `203.0.113.50` (Office)
   - `198.51.100.25` (Home)
   - `10.0.0.1` (VPN)
5. **Save**
6. **Try login from any of these IPs** → ✅ Should work!
7. **Try login from different IP** → ❌ Should be blocked

---

## Test Scenario 4: No IP Restrictions (Allow All)

1. **Login to Odoo**
2. **Go to Settings → Users → Select your user**
3. **Open "🔒 Allowed IP Addresses" tab**
4. **Delete all IP addresses** (leave the list empty)
5. **Save**
6. **Logout and login again** → ✅ Should work from ANY IP!

---

## Understanding IP Addresses

### Local Network IPs (Private IPs)
These are used within your local network:
- `192.168.x.x` - Most common home/office networks
- `10.x.x.x` - Large networks
- `172.16.x.x to 172.31.x.x` - Medium networks

⚠️ **Warning**: If you're behind a router/proxy, Odoo might see your router's IP, not your device's IP!

### Public IPs
These are visible on the internet:
- Example: `203.0.113.50`
- This is what you get from `curl ifconfig.me`

### Important Notes:
1. **If you're testing locally** (localhost): Use `127.0.0.1`
2. **If behind NAT/Router**: Use your public IP (from ifconfig.me)
3. **If using proxy**: Contact your IT admin for the correct IP

---

## Troubleshooting

### Problem: "Access Denied" but no detailed message

**Possible Causes:**
1. Odoo version compatibility issue
2. Browser caching the error page
3. Log file needs checking

**Solutions:**
1. **Check Odoo logs**:
   ```bash
   sudo tail -f /var/log/odoo/odoo-server.log
   # or
   grep "ACCESS DENIED" /var/log/odoo/odoo-server.log
   ```

2. **You should see in logs**:
   ```
   ACCESS DENIED - User: admin | IP: 203.0.113.50 not in allowed list: ['192.168.1.99']
   ```

3. **Clear browser cache** and try again

4. **Restart Odoo**:
   ```bash
   sudo systemctl restart odoo
   ```

### Problem: Can't find current IP in error message

**Solution:**
The error message now shows:
- Your current IP address
- List of allowed IPs
- Clear instructions

Example:
```
Access Denied! Your IP address (203.0.113.50) is not authorized.

Allowed IP addresses: 192.168.1.100, 10.0.0.50

Please contact your system administrator if you need access.
```

### Problem: Login works from wrong IP

**Possible Causes:**
1. Module not installed/updated properly
2. IP list is empty (allowing all IPs)
3. Testing with admin user that has no restrictions

**Solutions:**
1. **Verify module is installed**:
   - Go to Apps → Search "IP Access" → Should show "Installed"

2. **Check IP list**:
   - Settings → Users → Your User → Allowed IP Addresses tab
   - Make sure IPs are entered correctly

3. **Update the module**:
   ```bash
   ./odoo-bin -u user_login_restriction_by_ip -d your_database
   ```

---

## Security Best Practices

### ⚠️ IMPORTANT - Before Testing with Admin User:

1. **Create a test user first** - Don't test with your main admin account!
2. **Keep a backup admin** without IP restrictions
3. **Know your IP** before adding restrictions
4. **Test with non-critical user** first

### Safe Testing Procedure:

1. ✅ Create new test user: `testuser@company.com`
2. ✅ Add IP restrictions to test user only
3. ✅ Test login with test user
4. ✅ Verify error messages appear correctly
5. ✅ Only then apply to real users

### Emergency Access:

If you lock yourself out:

**Method 1: Remove IP restriction from database**
```bash
# Connect to database
psql -U odoo -d your_database

# Delete all IP restrictions for a user
DELETE FROM allowed_ips WHERE users_ip = (SELECT id FROM res_users WHERE login = 'admin');

# Or delete all IP restrictions
TRUNCATE TABLE allowed_ips;
```

**Method 2: Uninstall module**
```bash
./odoo-bin -d your_database -u user_login_restriction_by_ip --uninstall
```

---

## Verification Checklist

After updating the module, verify:

- [ ] Error message shows your current IP
- [ ] Error message shows list of allowed IPs
- [ ] Error message is user-friendly and clear
- [ ] Login fails with wrong IP
- [ ] Login succeeds with correct IP
- [ ] Log file records all attempts
- [ ] Session monitoring works (checks every 5 minutes)

---

## Expected Behavior Summary

| Scenario | IP List | Your IP | Result |
|----------|---------|---------|--------|
| Empty list | (none) | Any | ✅ Login OK |
| Has IPs, IP matches | 203.0.113.50 | 203.0.113.50 | ✅ Login OK |
| Has IPs, IP doesn't match | 192.168.1.99 | 203.0.113.50 | ❌ Access Denied + Message |
| Multiple IPs, one matches | 192.168.1.99, 203.0.113.50 | 203.0.113.50 | ✅ Login OK |
| Multiple IPs, none match | 192.168.1.99, 10.0.0.1 | 203.0.113.50 | ❌ Access Denied + Message |

---

## What Changed in the Fix

**Before:**
- Error message was generic: "Access Denied!"
- Didn't show current IP
- Didn't show allowed IPs

**After:**
- Shows your current IP address
- Shows list of all allowed IPs
- Clear instructions to contact admin
- Better error handling

**Example Error Message:**
```
Access Denied! Your IP address (203.0.113.50) is not authorized.

Allowed IP addresses: 192.168.1.100, 192.168.1.101

Please contact your system administrator if you need access.
```

---

## Need Help?

📧 **Email**: info@thelight-eg.com
🌐 **Website**: https://thelight.odoo.com

**The Light EG - Professional Odoo Solutions**
