from services.schema import Strategy
from services.core.player import Player
from services.core.rps_system import RPSSystem
from services.loop_engine import LoopEngine

def bar(count, total=50, width=20):
    n = int(count / total * width)
    return "█" * n + "·" * (width - n)

def main():
    # 初始化玩家和 RPSSystem
    players = [Player(seed=i) for i in range(1, 51)]  # 創建 50 個玩家
    rps_system = RPSSystem(
        gamma=0.2,
        epsilon=0.3,
    )
    loop_engine = LoopEngine(players, rps_system)

    # 運行多次遊戲循環，觀察策略權重的變化
    for loop_num in range(500):
        new_weights = loop_engine.run_loop(selection_strength=0.1)
        if loop_num % 10 == 0:  # 每 10 次循環打印一次策略權重
            strategy_counts = loop_engine.rps_system.popularity
            print(f"R{loop_num:4d}, " + " ".join(str(f"{s[:1]}: {bar(strategy_counts[s])}") for s in Strategy))


if __name__ == "__main__":
    main()
