import pyautogui
import time

LIKE_BUTTON_X, LIKE_BUTTON_Y = 1066, 594
PAUSE_X, PAUSE_Y = 820, 530
IDLE_X, IDLE_Y = LIKE_BUTTON_X, PAUSE_Y

def press_space(delay: float = 0.1):
  """
  Presses the spacebar once.
  Optional delay (seconds) can be added between press and release.
  """
  click_at(IDLE_X, IDLE_Y)
  pyautogui.keyDown('space')
  time.sleep(delay)
  pyautogui.keyUp('space')

def like():
  pyautogui.moveTo(LIKE_BUTTON_X, LIKE_BUTTON_Y)
  click_at(LIKE_BUTTON_X, LIKE_BUTTON_Y)
  reset()

def pause():
  click_at(PAUSE_X, PAUSE_Y)
  reset()

def reset():
  pyautogui.moveTo(IDLE_X, IDLE_Y)

def click_at(x: int, y: int, clicks: int = 1, interval: float = 0.1):
  """
  Clicks the mouse at a specific (x, y) coordinate.
  - clicks: number of times to click
  - interval: delay between clicks
  """
  pyautogui.click(x=x, y=y, clicks=clicks, interval=interval)

def get_mouse_pos():
  return pyautogui.position()