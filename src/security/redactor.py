"""Context redactor for AI-agent harness patterns (v250, inspired by zeekiankok92)."""

from typing import Any, Dict


class ContextRedactor:
    """Redacts sensitive fields before passing snapshots to agents or logs."""

    SENSITIVE_KEYS = {
        "api_key", "secret", "password", "private_key", "balance_exact", "account_id",
        "withdrawal_key", "mnemonic", "seed", "token", "auth", "credential",
        "wallet", "address", "private", "key", "passphrase"
    }

    def redact(self, data: Dict[str, Any]) -> Dict[str, Any]:
        redacted = {}
        for k, v in data.items():
            kl = k.lower()
            if kl in self.SENSITIVE_KEYS or any(s in kl for s in ("key", "secret", "password", "token", "auth", "private", "wallet", "mnemonic", "seed")):
                redacted[k] = "***REDACTED***"
            else:
                redacted[k] = v
        return redacted
