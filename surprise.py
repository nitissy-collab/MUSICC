import time
import random
import sys

# ================================
# 🎀 SURPRISE CODE FOR GIRLFRIEND
# ================================

class SurpriseForHer:
    def __init__(self, ACHAL):
        self.name = ACHAL
        
    def style_1_romantic(self):
        """💕 Classic Romantic Style"""
        print("\n" + "="*40)
        print("     💖 I LOVE YOU 💖")
        print("="*40)
        print(f"\nMy dearest {self.ACHAL},")
        print("\nEvery moment with you is a blessing.")
        print("You are my sunshine on cloudy days.")
        print("My heart beats only for you! ❤️")
        print("\nForever yours,")
        print("Your Secret Admirer 💕")
        
    def style_2_poetic(self):
        """🌸 Poetic Style"""
        print("\n" + "="*40)
        print("     🌸 ROSES ARE RED 🌸")
        print("="*40)
        print("\nRoses are red,")
        print("Violets are blue,")
        print(f"My heart belongs to {self.name},")
        print("And it always will be true!")
        print("\nIn your eyes I see stars,")
        print("In your smile I see grace,")
        print("You are my destiny,")
        print("My sweetest embrace! 🌟")
        
    def style_3_emoji_explosion(self):
        """🎉 Emoji Explosion Style"""
        emojis = ["💕", "❤️", "💖", "💘", "🌹", "💐", "🎁", "💍"]
        message = f"""
{'='*40}
💕💕💕💕💕💕💕💕💕💕💕💕💕
💕                          💕
💕   HEY {self.ACHAL.upper()}!   💕
💕   YOU'RE AMAZING! 🌟       💕
💕                          💕
💕💕💕💕💕💕💕💕💕💕💕💕💕
        """
        print(message)
        print(" ".join([random.choice(emojis) for _ in range(10)]))
        
    def style_4_ascii_heart(self):
        """❤️ ASCII Art Heart Style"""
        heart = """
            @@@@     @@@@
          @@    @@@@    @@
        @@                  @@
        @@                  @@
        @@   💘 I LOVE 💘   @@
          @@            @@
            @@@@      @@@@
                @@@@@@
        """
        print(heart)
        print(f"\n{self.name},")
        print("You make my heart flutter! 💓")
        print("Be my DREEM GIRL? 💕")
        
    def style_5_mystery(self):
        """🤫 Mystery Style"""
        hints = ["Cute", "Smart", "Amazing", "Beautiful"]
        print("\n" + "🔒"*20)
        print("\n🎯 GUESS WHO? 🎯")
        print("\nHere's a hint about this special person:")
        print(f">>> She is {random.choice(hints)} <<<")
        time.sleep(1)
        print(f">>> She makes my heart go {random.choice(['boom','pop','beat','skip'])}! <<<")
        time.sleep(1)
        print(f"\n🎉 IT'S {self.name.upper()}! 🎉")
        
    def run_all_styles(self):
        """Show all styles one by one"""
        styles = [
            self.style_1_romantic,
            self.style_2_poetic,
            self.style_3_emoji_explosion,
            self.style_4_ascii_heart,
            self.style_5_mystery
        ]
        
        for i, style in enumerate(styles, 1):
            print(f"\n\n🎬 PRESENTING STYLE {i}...")
            time.sleep(1)
            style()
            time.sleep(2)

# ================================
# 🎮 MAIN PROGRAM
# ================================

def main():
    print("\n" + "💝"*30)
    print("\n   🌹 SURPRISE GENERATOR 🌹")
    print("\n💝"*30)
    
    # Get her name
    her_name = input("\n👋 ACHAL: ").strip()
    
    if not her_name:
        print("ACHAL")
        return
    
    print("\n📜Choose your style:")
    print("  1. 💕 Romantic Message")
    print("  2. 🌸 Poetic Style")
    print("  3. 🎉 Emoji Explosion")
    print("  4. ❤️ ASCII Heart")
    print("  5. 🤫 Mystery Style")
    print("  6. 🎬 Run ALL Styles!")
    
    choice = input("\n🎯 Enter choice (1-6): ").strip()
    
    surprise = SurpriseForHer(her_name)
    
    options = {
        '1': surprise.style_1_romantic,
        '2': surprise.style_2_poetic,
        '3': surprise.style_3_emoji_explosion,
        '4': surprise.style_4_ascii_heart,
        '5': surprise.style_5_mystery,
        '6': surprise.run_all_styles
    }
    
    if choice in options:
        print("\n" + "🎁"*30)
        options[choice]()
        print("\n" + "🎁"*30)
    else:
        print("❌ Invalid choice!")

if __name__ == "__main__":
    main()