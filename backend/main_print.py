from services.schema import Strategy
from services.core.player import Player
from services.core.rps_system import RPSSystem
from services.loop_engine import LoopEngine
from stability_validator import StabilityValidator, wave_plot

def main():
    # 初始化模擬環境[cite: 1]
    players = [Player(seed=i) for i in range(1, 51)]
    # 使用你研究中常用的系統參數[cite: 1]
    rps_system = RPSSystem(gamma=0.2, epsilon=0.1) 
    loop_engine = LoopEngine(players, rps_system)

    # 初始化驗證器（窗口大小設為 60）
    validator = StabilityValidator(history_size=60)

    print(f"{'Loop':>5} | {'Stability Level':<25} | {'Oscilloscope Trace (A | D | B)'}")
    print("-" * 115)

    for loop_num in range(1001):
        # 運行模擬步進
        loop_engine.run_loop(selection_strength=0.1)
        
        # 獲取最新普及度數據並餵給驗證器
        strategy_counts = loop_engine.rps_system.popularity
        validator.update(strategy_counts)
        
        # 每隔 10 個週期進行一次視覺化與判定
        if loop_num % 10 == 0:
            level_str, score = validator.analyze()
            wave = wave_plot(strategy_counts, total=50)
            
            # 格式化統計字串
            counts_str = " ".join([f"{s.name[0]}:{strategy_counts.get(s, 0):2d}" for s in Strategy])
            
            # 終端機即時輸出[cite: 1]
            status_display = f"{level_str} ({score:.3f})"
            print(f"{loop_num:04d} | {status_display:<25} | {wave} | {counts_str}")

if __name__ == "__main__":
    main()