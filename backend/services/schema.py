from enum import StrEnum

class Strategy(StrEnum):
	"""定義遊戲中使用的策略類型。這些策略將被玩家選擇和更新權重。"""
	AGGRESSIVE = "Aggressive"
	DEFENSIVE = "Defensive"
	BALANCED = "Balanced"

# 定義玩家的人格特質。
PERSONALITY = (
	"impulsiveness",
	"caution",
	"greed",
	"optimism",
	"suspicion",
	"persistence",
	"randomness",
	"stability_seeking",
	"ambition",
	"patience",
	"curiosity",
	"fearfulness",
)
