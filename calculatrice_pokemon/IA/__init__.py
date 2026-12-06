"""Public opponent AI API and decision logging."""

from .opponent_ai import choose_action, evaluate_state, predict_player_action

__all__ = ["choose_action", "evaluate_state", "predict_player_action"]
