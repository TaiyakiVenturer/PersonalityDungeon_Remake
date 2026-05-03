from .schema import Strategy
from services.core.player import Player
from services.core.rps_system import RPSSystem
from services.core.evolution_engine import calculate_strategy_weights

class LoopEngine:
    """負責運行遊戲循環，管理玩家的策略選擇和獎勵分配。"""
    def __init__(self, players: list[Player], rps_system: RPSSystem | None = None):
        """
        初始化 LoopEngine。
        Args:
            players: 玩家列表，每個玩家都應該是 Player 類的實例。
            rps_system: RPSSystem 的實例，用於計算獎勵。
        """
        self.players = players
        self.rps_system = rps_system or RPSSystem()

    def run_loop(self, selection_strength: float = 0.05) -> dict[Strategy, float]:
        """
        運行一次遊戲循環，讓玩家選擇策略並根據結果分配獎勵。
        Args:
            selection_strength: 用於計算策略權重的選擇強度參數，默認為 0.05。
        """
        # 玩家選擇策略
        chosen_strategies = [p.choose_strategy() for p in self.players]

        # 更新 RPSSystem 的流行度統計
        self.rps_system.update_popularity(chosen_strategies)

        # 根據玩家選擇的策略計算獎勵並更新玩家的獎勵狀態
        for p in self.players:
            reward = self.rps_system.evaluate_reward(p.last_strategy)
            p.update_reward(reward)
        
        # 根據玩家的獎勵更新他們的策略權重
        new_weights = calculate_strategy_weights(self.players, selection_strength=selection_strength)
        for p in self.players:
            p.update_weights(new_weights)
        
        return new_weights  # 返回新的策略權重，供外部使用或測試驗證
