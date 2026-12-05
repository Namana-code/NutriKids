import base64
import hashlib
import hmac
import json
import os
import time
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

AUTH_SECRET_KEY = os.getenv("AUTH_SECRET_KEY", "change-this-secret-in-production-nutrikids")
WORKER_PASSCODE = os.getenv("WORKER_PASSCODE", "123456789")
TOKEN_TTL_SECONDS = int(os.getenv("TOKEN_TTL_SECONDS", "28800"))  # 8 hours

security_scheme = HTTPBearer(auto_error=False)


def verify_worker_passcode(passcode: str) -> bool:
    """Constant-time comparison for the Anganwadi worker passcode."""
    return hmac.compare_digest(passcode.encode("utf-8"), WORKER_PASSCODE.encode("utf-8"))


def create_access_token(worker_code: str, display_name: str) -> str:
    """Create a signed HMAC-SHA256 bearer token."""
    payload = {
        "sub": worker_code,
        "name": display_name,
        "exp": int(time.time()) + TOKEN_TTL_SECONDS,
    }
    payload_bytes = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    payload_b64 = base64.urlsafe_b64encode(payload_bytes).decode("utf-8")
    sig = hmac.new(AUTH_SECRET_KEY.encode("utf-8"), payload_b64.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{payload_b64}.{sig}"


def verify_access_token(token: str) -> dict:
    """Verify token signature and expiration."""
    try:
        payload_b64, sig = token.split(".", 1)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication token.")

    expected_sig = hmac.new(
        AUTH_SECRET_KEY.encode("utf-8"), payload_b64.encode("utf-8"), hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(sig, expected_sig):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication signature.")

    try:
        payload = json.loads(base64.urlsafe_b64decode(payload_b64.encode("utf-8")).decode("utf-8"))
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Malformed authentication token.")

    if payload.get("exp", 0) < int(time.time()):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session expired. Please sign in again.")

    return payload


def require_worker_auth(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
) -> dict:
    """FastAPI dependency to protect Anganwadi worker endpoints."""
    if not credentials or credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required. Please sign in as an Anganwadi worker.",
        )
    return verify_access_token(credentials.credentials)
