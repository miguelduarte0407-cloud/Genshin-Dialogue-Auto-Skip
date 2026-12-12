import time
import pyautogui
import keyboard

pyautogui.FAILSAFE = True

ACTIVATION_KEY = 'p'  
IS_RUNNING = False

print(f"=== Auto-Clicker para Diálogos de Genshin Impact ===")
print(f"Pressiona [{ACTIVATION_KEY.upper()}] para ATIVAR ou DESATIVAR o script.")
print("Para fechar o programa completamente, fecha esta janela ou pressiona Ctrl+C.")
print("--------------------------------------------------")

while True:
    if keyboard.is_pressed(ACTIVATION_KEY):
        IS_RUNNING = not IS_RUNNING
        status = "ATIVADO" if IS_RUNNING else "DESATIVADO"
        print(f"Script {status}!")
        time.sleep(0.8) 

    if IS_RUNNING:
        pyautogui.press('space')
        
        pyautogui.press('f')
        
        time.sleep(0.8)