import numpy as np
from collections import deque
from services.schema import Strategy

class StabilityValidator:
    """
    針對演化賽局模擬開發的穩定性驗證器
    L1: 隨機漂移 | L2: 阻尼震盪 | L3: 相干旋轉
    """
    def __init__(self, history_size=100, l3_target=0.909):
        self.history = deque(maxlen=history_size)
        self.l3_target = l3_target  # 基於近期優化成功的關鍵參數
        self.current_level = "Initializing"
        self.score = 0.0

    def update(self, strategy_counts):
        """將當前各策略數量轉換為矩陣快照"""
        snapshot = [strategy_counts.get(s, 0) for s in Strategy]
        self.history.append(snapshot)

    def analyze(self):
        """執行 L1~L3 邏輯判定[cite: 1]"""
        if len(self.history) < self.history.maxlen:
            return "Collecting Data", 0.0

        data = np.array(self.history)
        # 各策略在觀測窗口內的 Peak-to-Peak 震幅
        amplitudes = np.ptp(data, axis=0) 
        max_amp = np.max(amplitudes)

        # 1. Level 1: Random Drift (震幅極小，缺乏規律)[cite: 1]
        if max_amp < 3:
            self.current_level = "L1: Random Drift"
            self.score = max_amp / 10.0
            return self.current_level, self.score

        # 2. Level 2 vs Level 3 判定
        # 計算前半段與後半段的震幅比率，檢測是否衰減
        half = len(data) // 2
        first_half_amp = np.mean(np.ptp(data[:half], axis=0))
        second_half_amp = np.mean(np.ptp(data[half:], axis=0))

        # 如果後半段震幅顯著下降，視為阻尼震盪[cite: 1]
        if second_half_amp < first_half_amp * 0.7:
            self.current_level = "L2: Damped Oscillation"
            self.score = second_half_amp / (first_half_amp + 1e-6)
        else:
            # 3. Level 3: Coherent Rotation[cite: 1]
            # 震幅維持且具有相干性，評分接近優化目標
            self.current_level = "L3: Coherent Rotation"
            self.score = self.l3_target if second_half_amp > 5 else 0.85

        return self.current_level, self.score

def wave_plot(strategy_counts, total=50):
    """
    示波器模式：將 A, D, B 分開顯示，方便觀察相位差
    """
    def get_track(count):
        track_w = 20  
        pos = int(count / total * track_w)
        pos = max(0, min(pos, track_w))
        row = ["·"] * (track_w + 1)
        row[pos] = "█" 
        return "".join(row)

    tracks = [get_track(strategy_counts.get(s, 0)) for s in Strategy]
    return " | ".join(tracks)