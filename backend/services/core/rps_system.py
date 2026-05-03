from services.schema import Strategy

class RPSSystem:
    """石頭剪刀布系統，根據策略的流行度和循環優勢計算獎勵。"""
    def __init__(self, gamma: float = 0.2, epsilon: float = 0.0, base_reward: float = 10.0):
        """
        初始化 RPSSystem。
        Args:
            gamma (float): 流行度懲罰的強度。
            epsilon (float): 循環優勢的強度。
            base_reward (float): 基礎獎勵值。
        """
        # gamma 是流行度懲罰的強度，epsilon 是循環優勢的強度。
        self.gamma = gamma
        self.epsilon = epsilon
        # 基礎獎勵值，可以根據需要調整
        self.base_reward = base_reward

        # 儲存每個策略的流行度（被選擇的次數）
        self.popularity: dict[Strategy, int] = {s: 0 for s in Strategy}
        # 定義策略循環順序
        self.strategy_cycle = list(Strategy)
    
    def set_popularity(self, strategy: Strategy, count: int):
        """設定特定策略的流行度（被選擇的次數）。"""
        if strategy not in self.popularity:
            raise ValueError(f"Unknown strategy: {strategy!r}.")
        if count < 0:
            raise ValueError("Count must be non-negative.")

        self.popularity[strategy] = count

    def update_popularity(self, strategies: list[Strategy]):
        """根據玩家選擇的策略列表更新流行度統計。"""
        if not all(strategy in Strategy for strategy in strategies):
            raise ValueError("All strategies in input strategies must be in Strategy.")

        strategy_totals = {s: 0 for s in Strategy}
        for strategy in strategies:
            strategy_totals[strategy] += 1
        self.popularity.update(strategy_totals)

    def evaluate_reward(self, strategy: Strategy) -> float:
        """
        根據策略的流行度和循環優勢計算獎勵。
        Returns:
            計算出的獎勵值，應該是浮點數。
        """
        if strategy not in self.popularity:
            raise ValueError(f"Unknown strategy: {strategy!r}.")

        # 計算流行度懲罰 (越流行的策略獎勵越低)
        popularity_penalty = self.gamma * self.popularity[strategy]

        # 根據循環順序計算下一個和上一個策略
        strategy_index = self.strategy_cycle.index(strategy)
        prev_strategy = self.strategy_cycle[(strategy_index - 1) % len(self.strategy_cycle)]
        next_strategy = self.strategy_cycle[(strategy_index + 1) % len(self.strategy_cycle)]
        
        # 計算循環優勢的獎勵調整
        n_prev = self.popularity[prev_strategy]
        n_next = self.popularity[next_strategy]
        bonus = self.epsilon * (n_prev - n_next)

        # 最終獎勵 = 基礎獎勵 - 流行度懲罰 + 循環優勢獎勵
        return self.base_reward - popularity_penalty + bonus
