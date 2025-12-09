
"""
Simple OTP Authentication Module

Based on SecureAuthX structure but simplified for One-Time Password (OTP) usage.
"""

import secrets
import time

class SimpleOTPAuth:
    def __init__(self, ttl_seconds: int = 300):
        self.ttl = ttl_seconds
        self.active_otps = {}  # username -> (otp, expiry)

    def generate_otp(self, username: str) -> str:
        otp = f"{secrets.randbelow(1000000):06d}"
        expiry = int(time.time()) + self.ttl
        self.active_otps[username] = (otp, expiry)
        return otp

    def verify_otp(self, username: str, otp: str) -> bool:
        record = self.active_otps.get(username)
        if not record:
            return False
        stored_otp, expiry = record
        if int(time.time()) > expiry:
            return False
        return stored_otp == otp

if __name__ == "__main__":
    auth = SimpleOTPAuth()
    user = "alice"
    otp = auth.generate_otp(user)
    print("Generated OTP:", otp)
    print("Verify:", auth.verify_otp(user, otp))
