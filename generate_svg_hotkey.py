"""
This script automates the process of clicking on an image in Createc's STMAFM program to export it to svg format.
Tested on version STMAFM20240417 in a screen with 1920 x 1200 pixels.

Usage:
1. Save the first image manually in order to select the correct folder to save the rest of your images.
2. Run the script in any code editor. While running you will be able to export image in the current window using hotkey ctrl+e.
3. To stop the program just abort the process.
"""

from win32gui import GetWindowRect, GetForegroundWindow
import numpy as np
import pyautogui
import keyboard
import time

def export_stmafm():
    window_position = GetWindowRect(GetForegroundWindow())[:2]
    right_click_position = (window_position[0] + 50, window_position[1] + 50)

    # right click on image's location
    pyautogui.moveTo(right_click_position)
    pyautogui.click(button='right')
    time.sleep(0.05)
    
    if pyautogui.position()[1] <= 762:
        export_image_displacement = np.array([40, 190])
        save_svg_displacement = np.array([270, 260])
    else:
        export_image_displacement = np.array([40, -200])
        save_svg_displacement = np.array([270, -160])

    # click on "Export Image" option
    export_image_position = np.array(right_click_position) + export_image_displacement
    pyautogui.moveTo(export_image_position[0], export_image_position[1])
    pyautogui.click()
    time.sleep(0.1)

    # click on "Save *svg" option
    save_svg_position = np.array(right_click_position) + save_svg_displacement
    pyautogui.moveTo(save_svg_position[0], save_svg_position[1])
    pyautogui.click()
    time.sleep(0.5)

    # press "Enter"
    pyautogui.press('Enter')
    time.sleep(0.05)


keyboard.add_hotkey('ctrl+e', export_stmafm)
keyboard.wait()
