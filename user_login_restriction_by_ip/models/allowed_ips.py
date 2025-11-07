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

from odoo import api, models, fields, _
from odoo.http import request
from odoo.exceptions import UserError, AccessDenied, AccessError
import logging
import re

_logger = logging.getLogger(__name__)


class ResUsersInherit(models.Model):
    """Extends res.users model to add IP restriction functionality"""
    _inherit = 'res.users'

    allowed_ips = fields.One2many(
        'allowed.ips',
        'users_ip',
        string='Allowed IP Addresses',
        help="List of IP addresses from which this user is allowed to login. "
             "Leave empty to allow login from any IP address."
    )

    @classmethod
    def _login(cls, db, credential, **kwargs):
        """
        Override the login method to enforce IP-based access restriction.

        This method checks if the user has any allowed IPs configured.
        If yes, it validates that the login attempt is coming from one of those IPs.
        If the IP is not in the allowed list, login is denied.
        """
        # Call parent method to perform standard authentication
        user_id = super(ResUsersInherit, cls)._login(db, credential, **kwargs)

        if not user_id:
            return False

        login = credential.get('login')
        ip_address = request.httprequest.environ.get('REMOTE_ADDR', '')

        try:
            # In Odoo 18, _login returns a dict with 'uid', not just the ID
            if isinstance(user_id, dict):
                actual_user_id = user_id.get('uid')
            else:
                actual_user_id = user_id

            # Get user model with sudo to bypass access rights during login
            Users = request.env['res.users'].sudo()
            user = Users.browse(actual_user_id)

            # Get list of allowed IPs for this user
            allowed_ips_list = user.allowed_ips.mapped('ip_address')

            _logger.info(
                f"Login attempt - User: {login} | "
                f"From IP: {ip_address} | "
                f"Allowed IPs: {allowed_ips_list if allowed_ips_list else 'Any'}"
            )

            # If user has allowed IPs configured, validate the current IP
            if allowed_ips_list and ip_address not in allowed_ips_list:
                _logger.warning(
                    f"ACCESS DENIED - User: {login} | "
                    f"IP: {ip_address} not in allowed list: {allowed_ips_list}"
                )

                # Store error message in session for display on login page
                error_message = (
                    "🚫 Access Denied!\n\n"
                    "Your IP address (%s) is not authorized to access this account.\n\n"
                    "Please contact your system administrator if you need access from this location."
                    % ip_address
                )

                request.session['ip_restriction_error'] = error_message
                raise AccessDenied(error_message)

            _logger.info(f"ACCESS GRANTED - User: {login} | IP: {ip_address}")
            return user_id

        except AccessDenied:
            # Re-raise AccessDenied with the message intact
            raise
        except Exception as e:
            _logger.error(
                f"Error during IP validation for user {login}: {str(e)}",
                exc_info=True
            )
            # In case of any error, deny access for security
            raise AccessDenied("An error occurred during login. Please contact your system administrator.")


class AllowedIPs(models.Model):
    """Model to store allowed IP addresses for users"""
    _name = 'allowed.ips'
    _description = 'Allowed IP Addresses for User Access'
    _order = 'ip_address'

    users_ip = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        ondelete='cascade',
        help="The user for whom this IP address is allowed"
    )
    ip_address = fields.Char(
        string='IP Address',
        required=True,
        help="Enter the IP address (e.g., 192.168.1.100 or 10.0.0.1)"
    )

    @api.constrains('ip_address')
    def _check_ip_address_format(self):
        """Validate IP address format"""
        ipv4_pattern = re.compile(r'^(\d{1,3}\.){3}\d{1,3}$')

        for record in self:
            if not ipv4_pattern.match(record.ip_address):
                raise UserError(_(
                    "Invalid IP Address Format!\n\n"
                    "Please enter a valid IPv4 address (e.g., 192.168.1.100)"
                ))

            # Validate each octet is between 0-255
            octets = record.ip_address.split('.')
            for octet in octets:
                if not 0 <= int(octet) <= 255:
                    raise UserError(_(
                        "Invalid IP Address!\n\n"
                        "Each part of the IP address must be between 0 and 255."
                    ))

    @api.constrains('ip_address', 'users_ip')
    def _check_duplicate_ip(self):
        """Check for duplicate IP addresses for the same user"""
        for record in self:
            duplicate = self.search([
                ('id', '!=', record.id),
                ('users_ip', '=', record.users_ip.id),
                ('ip_address', '=', record.ip_address)
            ], limit=1)

            if duplicate:
                raise UserError(_(
                    "Duplicate IP Address!\n\n"
                    "This IP address (%s) is already added for this user."
                ) % record.ip_address)

    def name_get(self):
        """Display IP address with user name"""
        result = []
        for record in self:
            name = f"{record.ip_address} ({record.users_ip.name})"
            result.append((record.id, name))
        return result
