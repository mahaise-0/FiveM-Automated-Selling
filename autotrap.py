#import pyautogui
import time
import pydirectinput
pydirectinput.FAILSAFE = False
# Optional: A short delay to switch to the target application window
# after starting the script.
def autotrap():
    time.sleep(1)  
    count = 0
    while True:
        count+=1
        # Press F8
        #pyautogui.press('0')
        pydirectinput.press('0')
        # # Type the command /selldrug
        # pyautogui.typewrite('/selldrug')
        #pyautogui.typewrite('0')
        if count > 300:
            pydirectinput.press('1')
            time.sleep(10)
            pydirectinput.press('2')
            time.sleep(5)
            count = 0


        # Optional: Press Enter if needed
        # pyautogui.press('enter')

        # Wait 15-30 seconds before repeating
        time.sleep(5)  # adjust as needed

def autogym():
    count = 0
    time.sleep(1)  
    while True:           
        count+=1
 
        pydirectinput.press('e')
        time.sleep(3.10)  # adjust as needed
        pydirectinput.press('space')
        time.sleep(2)  # adjust as needed
        # if count > 100:
            # pydirectinput.press('1')
            # time.sleep(10)
            # pydirectinput.press('2')
            # time.sleep(5)
            # count = 0


        # Optional: Press Enter if needed
        # pyautogui.press('enter')

        # Wait 15-30 seconds before repeating


def bullytrap():
    time.sleep(1)
    while True:           
        pydirectinput.press('0')
        time.sleep(14)
        pydirectinput.press('e')
        time.sleep(7)

def sobtrap():
    time.sleep(1) 
    count = 0
    while True:           
        pydirectinput.press('9')
        #pydirectinput.press('9')
        #pydirectinput.press('8')
        time.sleep(15)
        pydirectinput.press('e')

def sawlauto():
    while True:
        pydirectinput.press('9')
        time.sleep(5)
        
         


if __name__ == "__main__":
    # Call the autotrap function
    #autotrap()
    #autogym()
    #bullytrap()
    #sobtrap()
    sawlauto()
