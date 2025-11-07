/** @odoo-module **/
/**
 * User Login Restriction by IP Service
 *
 * This service monitors user's IP address and automatically logs them out
 * if their IP changes to a non-whitelisted address during the session.
 *
 * @module user_login_restriction_by_ip
 * @copyright 2025 The Light EG
 * @license AGPL-3
 */

import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";

export const accessRestrictionService = {
    dependencies: [],

    start(env) {
        let isChecking = false;
        let checkInterval = null;

        /**
         * Check if user's current IP is in their allowed list
         * If not allowed, automatically log them out
         */
        async function checkUserIP() {
            if (isChecking) return;
            isChecking = true;

            try {
                const result = await rpc('/get_ip');

                // If result is false or is_allowed is false, logout user
                if (result === false || (result && result.is_allowed === false)) {
                    console.warn('[IP Restriction] User IP not allowed, logging out...');
                    window.location.replace("/web/session/logout");
                }
            } catch (error) {
                console.error('[IP Restriction] Error checking IP:', error);
            } finally {
                isChecking = false;
            }
        }

        // Check IP immediately when service starts
        checkUserIP();

        // Check IP every 5 minutes (300000ms) for session monitoring
        checkInterval = setInterval(checkUserIP, 300000);

        // Also check on user activity
        function onUserActivity() {
            checkUserIP();
        }

        // Listen to various user activities
        document.addEventListener('mouseup', onUserActivity);
        document.addEventListener('keyup', onUserActivity);
        document.addEventListener('click', onUserActivity);

        // Cleanup function
        return {
            stop() {
                if (checkInterval) {
                    clearInterval(checkInterval);
                }
                document.removeEventListener('mouseup', onUserActivity);
                document.removeEventListener('keyup', onUserActivity);
                document.removeEventListener('click', onUserActivity);
            }
        };
    }
};

// Register the service
registry.category("services").add("user_login_restriction_by_ip", accessRestrictionService);
