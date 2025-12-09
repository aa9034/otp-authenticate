# Simple OTP Authentication

This module provides a minimal One-Time Password (OTP) authentication
system, inspired by the structure of SecureAuthX.

## Features

-   Generate numeric OTP codes
-   Time-limited OTP validation
-   Lightweight single-file module
-   No external dependencies

## Usage

### Generate OTP

``` python
from simple_otp import SimpleOTPAuth

auth = SimpleOTPAuth()
code = auth.generate_otp("alice")
print(code)
```

### Verify OTP

``` python
auth.verify_otp("alice", code)
```

## Notes

-   OTPs expire after a default of **5 minutes**.
-   Suitable for testing, demos, or simple authentication flows.
