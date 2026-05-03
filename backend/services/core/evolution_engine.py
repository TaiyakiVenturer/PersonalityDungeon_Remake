from math import exp

from services.schema import Strategy
from .player import Player

def calculate_strategy_weights(players: list[Player], selection_strength: float = 0.05) -> dict[Strategy, float]:
    """
    根據玩家的策略選擇和獎勵計算每個策略的權重。
    Args:
        players: 玩家列表，每個玩家都有 last_strategy 和 last_reward 屬性。
        selection_strength: 決定獎勵對權重影響程度的參數，值越大表示獎勵對權重的影響越大。
    Returns:
        包含每個策略權重的字典，鍵是 Strategy，值是對應的權重。
    """
    if not players:
        raise ValueError("Player list cannot be empty.")
    if selection_strength < 0:
        raise ValueError("Selection strength must be non-negative.")

    # 初始化策略總和和計數
    strategy_totals = {s: 0.0 for s in Strategy}
    strategy_counts = {s: 0 for s in Strategy}
    reward_sum = 0.0

    # 累加每個策略的獎勵總和和計數
    for player in players:
        if player.last_strategy is None or player.last_reward is None:
            continue
        strategy_totals[player.last_strategy] += player.last_reward
        strategy_counts[player.last_strategy] += 1
        reward_sum += player.last_reward

    if sum(strategy_counts.values()) == 0:
        # 如果沒有任何策略被選擇，則返回均等權重
        return {s: 1.0 for s in Strategy}

    # 計算所有玩家的平均獎勵
    reward_avg = reward_sum / sum(strategy_counts.values())

    # 計算每個策略的增長因子，表示該策略的平均獎勵相對於整體平均獎勵的增長程度
    strategy_growth = {}
    for strategy in Strategy:
        strategy_avg = strategy_totals[strategy] / strategy_counts[strategy] if strategy_counts[strategy] > 0 else reward_avg
        strategy_growth[strategy] = strategy_avg - reward_avg
    
    # 根據增長因子和選擇強度計算權重，使用指數函數來放大差距
    strategy_weights = {s: max(exp(selection_strength * strategy_growth[s]), 1e-6) for s in Strategy}
    
    # 將增長因子轉換為權重，並進行正規化
    mean_weight = sum(strategy_weights.values()) / len(Strategy)
    final_weights = {s: strategy_weights[s] / mean_weight for s in Strategy}

    return final_weights
