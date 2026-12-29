# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| 0.2.x | Yes |
| < 0.2 | No |

## Reporting a vulnerability

Please report security vulnerabilities privately through GitHub:
open the repository's **Security** tab and choose **Report a vulnerability**
(private vulnerability reporting). Do not open a public issue, and do not
include exploit details or real contract text in public discussions.

You can expect an acknowledgement within a few days. Once a fix is ready, it
will be released with credit to the reporter unless anonymity is requested.

## Security notes for self-hosting

- ClauseGuard's demo stores accounts and analyses in a local SQLite database
  (`clauseguard.db` by default). Keep that file private and back it up
  securely; it contains the contract text users analysed.
- Passwords are PBKDF2-hashed and sessions expire after 7 days.
- Serve the app behind HTTPS (for example via a reverse proxy) before
  exposing it beyond your own machine, and change the demo account password
  or remove the demo account in any shared deployment.
- The analysis pipeline is deterministic and offline: contract text is not
  sent to any third-party service by default.
