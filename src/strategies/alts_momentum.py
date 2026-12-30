"""Enhanced momentum strategy for major alts (v250)."""

from typing import Any, Dict
from .base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    """Liquidity-aware momentum with relative strength, OBV/ADX, Ichimoku, and CCI (v250)."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        rsi = market_snapshot.get("rsi", 50)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        obv_trend = market_snapshot.get("obv_trend", 1.0)
        relative = market_snapshot.get("relative_strength_btc", 1.0)
        adx = market_snapshot.get("adx", 20.0)
        ichimoku_bullish = market_snapshot.get("ichimoku_bullish", False)
        cci = market_snapshot.get("cci", 0.0)
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)

        if anomaly_score > 0.62 or liquidity < 1_150_000:
            return {"action": "hold", "confidence": 0.93, "size_hint": 0.0, "rationale": "Anomaly or low liquidity", "metadata": {"asset_class": "Alts", "style": "v250"}}

        if rsi > 53.5 and volume_ratio > 1.07 and obv_trend > 1.0 and relative > 1.035 and adx > 21.5 and ichimoku_bullish and abs(cci) < 160:
            action = "buy"
            confidence = 0.81
            size_hint = 0.0105
            rationale = "Alt momentum with volume/OBV, relative strength, ADX, Ichimoku, and CCI confirmation"
        else:
            action = "hold"
            confidence = 0.22
            size_hint = 0.0
            rationale = "Insufficient alt momentum alignment"

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"asset_class": "Alts", "style": "momentum-v250", "adx": adx, "obv_trend": obv_trend, "ichimoku_bullish": ichimoku_bullish, "cci": cci},
        }
