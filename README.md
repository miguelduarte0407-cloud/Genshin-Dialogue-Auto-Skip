# Genshin-Dialogue-Auto-Skip
Python script that automates advancing dialogue in Genshin Impact by simulating keystrokes, providing a simple workaround for the lack of a native dialogue skip button.

# Genshin Impact Dialogue Auto-Clicker

Since **Genshin Impact** does not have a native dialogue skip button, this Python script automates advancing through long conversations and selecting dialogue options, saving you from repeatedly pressing keys manually.

> [!IMPORTANT]
> **Run as Administrator:** Because Genshin Impact runs with elevated privileges, Windows will block simulated keystrokes from standard terminals. You **must** run your terminal or IDE as **Administrator** for the script to work in-game.

## How It Works

The script runs in the background and automatically alternates between the game's two primary interaction keys:
* **`Space`:** Advances standard dialogue text boxes.
* **`F`:** Selects dialogue response choices and interacts with prompts.

## Controls

* **Start / Pause:** Press **`P`** to toggle the auto-clicker on or off.
* **Emergency Stop (Failsafe):** Quickly move your mouse cursor to any of the **four corners of your screen** to immediately abort the script.
* **Exit Program:** Press **`Ctrl + C`** in the terminal or close the console window.

## Requirements & Usage

1. Make sure you have **Python 3** installed.
2. Install the required libraries:
   ```bash
   pip install pyautogui keyboard
