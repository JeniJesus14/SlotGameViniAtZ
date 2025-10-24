from fastapi import APIRouter
import random

router = APIRouter()

symbols = ["🍒", "🍋", "🍉", "⭐"]

@router.get("/spin/{player_name}")
def spin(player_name: str):
    bet_amount = 50
    result = [random.choice(symbols) for _ in range(3)]
    win = len(set(result)) == 1
    reward = 100 if win else 0

    return {
        "player": player_name,
        "result": result,
        "win": win,
        "reward": reward,
        "message": "🎉 You Win!" if win else "Try Again!"
    }
 