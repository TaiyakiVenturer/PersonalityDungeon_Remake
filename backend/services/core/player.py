import random
from math import exp

from services.schema import Strategy

class Player:
    """玩家類別，包含策略選擇和權重更新的邏輯。"""
    def __init__(self, seed: int | None = None):
        # 做出各決定的機率
        self.strategy_weights: dict[Strategy, float] = {s: 1.0 for s in Strategy}
        # 決定偏好，正值增加被選中機率，負值減少被選中機率
        self.strategy_biases: dict[Strategy, float] = {s: 0.0 for s in Strategy}
        # 玩家最後使用的策略
        self.last_strategy: Strategy | None = None
        # 玩家最後獲得的獎勵
        self.last_reward: float | None = None

        # 用於決策的隨機數生成器，確保在相同種子下行為一致
        self._rng = random.Random(seed)
    
    def choose_strategy(self) -> Strategy:
        """
        根據當前的策略權重和偏好選擇一個策略。
        權重和偏好會影響被選中策略的機率。
        Returns:
            選擇的策略，必須是 STRATEGY_SPACE 中的一個。
        """
        weights = []
        for strategy in Strategy:
            base_prob = max(1e-9, float(self.strategy_weights.get(strategy)))
            bias = max(-6.0, min(6.0, float(self.strategy_biases.get(strategy))))
            eff_prob = base_prob * exp(bias)  # e^bias
            weights.append(eff_prob)
        
        self.last_strategy = self._rng.choices(list(Strategy), weights=weights, k=1)[0]
        return self.last_strategy

    def update_weights(self, new_weights: dict[Strategy, float]):
        """
        更新策略權重。new_weights 必須包含 STRATEGY_SPACE 中的所有策略，且不能包含其他策略。
        Args:
            new_weights: 包含 STRATEGY_SPACE 中所有策略的權重字典。
        Raises:
            ValueError: 如果 new_weights 中的策略不在 STRATEGY_SPACE 中，或缺少 STRATEGY_SPACE 中的策略。
        """
        if not all(strategy in Strategy for strategy in new_weights):
            raise ValueError("Player: All strategies in new_weights must be in Strategy.")

        if len(new_weights) != len(Strategy):
            raise ValueError("Player: new_weights must contain all strategies in Strategy.")

        self.strategy_weights = new_weights.copy()

    def update_reward(self, reward: float):
        """
        更新玩家的獎勵。這個方法可以用來記錄玩家的表現。
        Args:
            reward: 玩家獲得的獎勵值，應該是浮點數。
        """
        self.last_reward = float(reward)
