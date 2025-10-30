# Reels Gesture Control

## Overview

This project is a case study on using **hand tracking** and **gesture detection** to control Instagram Reels.  
It maps specific hand gestures to specific actions on the web broswer, enabling touch-free control.

### Current Gesture Mappings
| Gesture | Description | Action |
|----------|--------------|--------|
| (L sign) | Thumb + Index | Scroll |
| (Victory) | Index + Middle | Like / Unlike |
| (OK sign) | Middle + Ring + Pinky | Pause |

---

## Usage

Download the **ResNet152** pretrained weights (`.pth`) from [here]('https://rndml-team-cv.obs.ru-moscow-1.hc.sbercloud.ru/datasets/hagrid_v2/models/ResNet152.pth') and place them in your `/configs` folder.

To modify gesture mappings:

1. Open `constants.py` and locate the gesture index values.  
2. Update the gesture indices in `demo_ff.py` to assign new gestures to actions.  
3. Adjust the **x** and **y** coordinates to match your screen resolution—these are used for simulating mouse clicks at specific pixel positions.

### Debugging & Calibration

To display your current mouse position in pixels, **uncomment** the following lines in `demo_ff.py`:
```python
x, y = autogui.get_mouse_pos()
cv2.putText(frame, f'Mouse pos: ({x}, {y})', (10, 200), FONT, 1, (0, 0, 0), thickness=2)
```

To visualize output frames for debugging, also **uncomment**:
```python
cv2.putText(...)
cv2.imshow(...)
```

### Running the Program

Run this command in your terminal:
```bash
python demo_ff.py -p configs/ResNet152.yaml
```

---

## References

Parts of this project are based on the following paper and repository:  
- [**Hagrid: Hand Gesture Recognition Dataset**](https://arxiv.org/abs/2206.08219)  
- [GitHub Repository](https://github.com/hukenovs/hagrid)

Borrowed components include:
- **ResNet152** classification model and pretrained weights  
- Supporting utility files used by `demo_ff.py`
- Base file `demo_ff.py`
