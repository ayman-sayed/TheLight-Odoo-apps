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

from odoo import http
from odoo.http import request
from odoo.addons.web.controllers.home import Home
from odoo.exceptions import AccessDenied
import logging

_logger = logging.getLogger(__name__)


class WebLoginInherit(Home):
    """Override web login to show IP restriction error messages"""

    @http.route()
    def web_login(self, redirect=None, **kw):
        """Override web_login to catch and display IP restriction errors"""

        # Store IP restriction error in request params if it exists
        if request.session.get('ip_restriction_error'):
            error_msg = request.session.pop('ip_restriction_error')
            request.params['error'] = error_msg

        # Call parent method
        response = super(WebLoginInherit, self).web_login(redirect=redirect, **kw)

        return response


class IPRestrictionController(http.Controller):
    """Controller for IP restriction related endpoints"""

    @http.route('/get_ip', auth='user', type='json', methods=['POST'])
    def get_current_ip(self):
        """
        Get current user's IP address and check if it's allowed.

        Returns:
            dict: {
                'ip_address': str - Current IP address
                'is_allowed': bool - Whether IP is in allowed list
                'allowed_ips': list - List of allowed IPs for this user
            }
        """
        try:
            ip_address = request.httprequest.environ.get('REMOTE_ADDR', 'Unknown')
            user = request.env.user
            allowed_ips = user.allowed_ips.mapped('ip_address')

            result = {
                'ip_address': ip_address,
                'is_allowed': True if not allowed_ips else (ip_address in allowed_ips),
                'allowed_ips': allowed_ips,
                'has_restrictions': bool(allowed_ips)
            }

            _logger.info(f"IP Check - User: {user.name} | IP: {ip_address} | Allowed: {result['is_allowed']}")

            return result

        except Exception as e:
            _logger.error(f"Error in get_current_ip: {str(e)}", exc_info=True)
            return {
                'ip_address': 'Error',
                'is_allowed': False,
                'allowed_ips': [],
                'has_restrictions': False,
                'error': str(e)
            }
