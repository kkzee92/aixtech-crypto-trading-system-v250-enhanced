# Architecture Overview (v250)

Modular educational framework for automated cryptocurrency trading information systems.

- **Data Layer**: Market feeds with anomaly pre-filtering, multi-source validation, and rate-limit/circuit-breaker stubs.
- **Strategy Layer**: Per-asset-class multi-factor modules with adaptive indicators (ADX, OBV, Ichimoku, CCI proxy, etc.) and dynamic confluence.
- **Risk Gate**: Deterministic, hard-coded checks that cannot be bypassed by signals (including Ichimoku/CCI preference).
- **Security Layer**: Zero-trust, expanded redaction, immutable HMAC-chained audit logs, AI-agent harness patterns from zeekiankok92.
- **Execution**: Paper / simulation only.

All components emphasize capital preservation, auditability, and least privilege.
