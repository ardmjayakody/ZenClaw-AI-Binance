# Project Name: ZenClaw AI Assistant
# Framework: Built with OpenClaw for #AIBinance Challenge
# Function: Monitor trading stress and trigger mindset reset via Crypto-Snake game.

import time

class ZenClawAssistant:
    def __init__(self):
        self.loss_count = 0
        print("--- ZenClaw AI Initialized (OpenClaw Framework) ---")

    def check_market_stress(self, pnl):
        if pnl < 0:
            self.loss_count += 1
            print(f"Alert: Loss detected. Stress Level: {self.loss_count}/3")
        else:
            self.loss_count = 0
            print("Status: Trade profitable. Mindset stable.")

        if self.loss_count >= 3:
            self.trigger_zen_break()

    def trigger_zen_break(self):
        print("\n[!] CRITICAL STRESS DETECTED")
        print("[!] ZenClaw: Stopping trading activity to protect your capital.")
        print("[!] ACTION: Launching 'Crypto Snake' Reset Game...")
        # Imagine the Snake Game launches here for 5 minutes
        time.sleep(1)
        print("[!] Goal: Recover emotional balance before the next entry.\n")

# Simulation for Binance Review Team
if __name__ == "__main__":
    bot = ZenClawAssistant()
    trading_history = [-10, -20, -15] # Simulating 3 losses
    
    for loss in trading_history:
        bot.check_market_stress(loss)
