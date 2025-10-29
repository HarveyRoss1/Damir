import subprocess
from datetime import datetime

def update_readme():
    """Автоматты түрде README.md файлын жаңарту"""
    try:
        with open("README.md", "a", encoding="utf-8") as f:
            f.write(f"\n*Автоматты жаңарту:* {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        print("✅ README.md файлы жаңартылды.")
    except Exception as e:
        print(f"⚠️ README.md жаңартуда қате: {e}")

def run_git_commands(commit_message="Автоматты commit"):
    """Git командаларын орындау"""
    commands = [
        ["git", "add", "."],
        ["git", "commit", "-m", commit_message],
        ["git", "push", "origin", "main"]
    ]
    
    for cmd in commands:
        try:
            print(f"🔹 Орындау: {' '.join(cmd)}")
            subprocess.run(cmd, check=True)
        except subprocess.CalledProcessError as e:
            print(f"⚠️ Қате орын алды: {e}")
            break

if __name__ == "__main__":
    update_readme()
    message = input("Commit хабарламасын енгізіңіз (бос қалдырсаңыз — 'Автоматты commit'): ").strip()
    if not message:
        message = "Автоматты commit"
    run_git_commands(message)
