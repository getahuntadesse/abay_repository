"""
Protect the obfuscated Django admin path (SAR 6.3).
"""
import logging
import re
from django.conf import settings
from django.core.cache import cache
from django.http import HttpResponse, HttpResponseForbidden

logger = logging.getLogger(__name__)


def get_client_ip(request):
    # nginx sets X-Real-IP to the real peer address; X-Forwarded-For can be faked by the client
    return (request.META.get("HTTP_X_REAL_IP") or request.META.get("REMOTE_ADDR") or "").strip()


class AdminPathSecurityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        path = (getattr(settings, "ADMIN_URL_PATH", "secure-abay-admin") or "secure-abay-admin").strip("/")
        self.admin_prefix = "/" + path + "/"

    def __call__(self, request):
        try:
            path = request.path or ""
            if path.startswith(self.admin_prefix) or path.rstrip("/") == self.admin_prefix.rstrip("/"):
                allowed = getattr(settings, "ADMIN_ALLOWED_IPS", None) or []
                ip = get_client_ip(request)
                if allowed and ip not in allowed:
                    logger.warning("Admin access denied for IP %s path=%s", ip, path)
                    return HttpResponseForbidden("Admin access is restricted.")
                user = getattr(request, "user", None)
                uname = getattr(user, "username", "-") if user is not None else "-"
                logger.info("Admin path access IP=%s user=%s path=%s", ip, uname, path)
        except Exception as e:
            logger.exception("AdminPathSecurityMiddleware error: %s", e)
        login_post = request.method == "POST" and (request.path or "").startswith(self.admin_prefix + "login")
        if login_post:
            ip = get_client_ip(request)
            uname = re.sub(r"[^a-z0-9_.@-]", "_", (request.POST.get("username") or "").strip().lower()[:150])
            if cache.get("admin_lock_ip_" + ip) or (uname and cache.get("admin_lock_user_" + uname)):
                logger.warning("Admin login locked ip=%s user=%s", ip, uname)
                return HttpResponse("Too many failed attempts. Try again later.", status=429)
        response = self.get_response(request)
        if login_post:
            self._count(ip, uname, response.status_code == 200)
        return response

    def _count(self, ip, uname, failed):
        limit = int(getattr(settings, "LOGIN_MAX_ATTEMPTS", 5))
        secs = int(getattr(settings, "LOGIN_LOCKOUT_SECONDS", 900))
        pairs = [("admin_fail_ip_" + ip, "admin_lock_ip_" + ip)]
        if uname:
            pairs.append(("admin_fail_user_" + uname, "admin_lock_user_" + uname))
        for fail_key, lock_key in pairs:
            if not failed:
                cache.delete_many([fail_key, lock_key])
                continue
            n = cache.get(fail_key, 0) + 1
            cache.set(fail_key, n, secs)
            if n >= limit:
                cache.set(lock_key, 1, secs)
