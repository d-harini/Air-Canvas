import cv2
import mediapipe as mp
import numpy as np
import math
from PIL import Image, ImageDraw, ImageFont
import time


# =========================================================
# AIR CANVAS
# =========================================================
#
# COLOURS:
# R = Red
# G = Green
# B = Blue
# Y = Yellow
# P = Pink
# O = Orange
# C = Cyan
# W = White
#
# EMOJIS:
# 1 = Heart
# 2 = Star
# 3 = Smile
# 4 = Flower
# 5 = Fire
# 6 = Diamond
#
# M = AESTHETIC TWO-HAND MAGIC BALL
# SPACE = CLEAR
# Q = EXIT
# =========================================================


# =========================================================
# CAMERA
# =========================================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Camera could not be opened.")
    exit()


# =========================================================
# MEDIAPIPE
# =========================================================

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)


# =========================================================
# CANVAS
# =========================================================

canvas = None


# =========================================================
# DEFAULT SETTINGS
# =========================================================

color = (255, 0, 0)       # Blue
brush_size = 6

mode = "DRAW"

current_emoji = "❤️"

prev_x = None
prev_y = None

last_emoji_time = 0


# =========================================================
# COLOURS
# =========================================================

colors = {
    ord('r'): (0, 0, 255),       # RED
    ord('g'): (0, 255, 0),       # GREEN
    ord('b'): (255, 0, 0),       # BLUE
    ord('y'): (0, 255, 255),     # YELLOW
    ord('p'): (255, 0, 255),     # PINK
    ord('o'): (0, 165, 255),     # ORANGE
    ord('c'): (255, 255, 0),     # CYAN
    ord('w'): (255, 255, 255)    # WHITE
}


# =========================================================
# EMOJIS
# =========================================================

emojis = {
    ord('1'): "❤️",
    ord('2'): "⭐",
    ord('3'): "😊",
    ord('4'): "🌸",
    ord('5'): "🔥",
    ord('6'): "💎"
}


# =========================================================
# EMOJI FONT
# =========================================================

emoji_font_path = r"C:\Windows\Fonts\seguiemj.ttf"

try:
    emoji_font = ImageFont.truetype(
        emoji_font_path,
        55
    )
except:
    emoji_font = ImageFont.truetype(
        r"C:\Windows\Fonts\segoeui.ttf",
        55
    )


# =========================================================
# DRAW EMOJI
# =========================================================

def draw_emoji(frame, emoji, x, y):

    img = Image.fromarray(
        cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    )

    draw = ImageDraw.Draw(img)

    draw.text(
        (x - 28, y - 30),
        emoji,
        font=emoji_font,
        embedded_color=True
    )

    frame[:] = cv2.cvtColor(
        np.array(img),
        cv2.COLOR_RGB2BGR
    )

    return frame


# =========================================================
# AESTHETIC MAGIC BALL
# =========================================================

def draw_magic_ball(frame, x1, y1, x2, y2):

    # -----------------------------------------------------
    # TIME
    # -----------------------------------------------------

    current_time = time.time()


    # -----------------------------------------------------
    # FIND CENTER BETWEEN BOTH HANDS
    # -----------------------------------------------------

    center_x = int((x1 + x2) / 2)
    center_y = int((y1 + y2) / 2)


    # -----------------------------------------------------
    # DISTANCE BETWEEN HANDS
    # -----------------------------------------------------

    distance = math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )


    # -----------------------------------------------------
    # BALL SIZE
    # -----------------------------------------------------

    radius = int(
        np.clip(
            distance * 0.25,
            35,
            90
        )
    )


    # =====================================================
    # SLOWLY CHANGING AESTHETIC COLOUR
    # =====================================================

    hue = int(
        (current_time * 18) % 180
    )

    hsv = np.uint8(
        [[[hue, 150, 255]]]
    )

    bgr = cv2.cvtColor(
        hsv,
        cv2.COLOR_HSV2BGR
    )[0][0]

    magic_color = (
        int(bgr[0]),
        int(bgr[1]),
        int(bgr[2])
    )


    # =====================================================
    # SOFT LARGE GLOW
    # =====================================================

    glow = np.zeros_like(frame)

    cv2.circle(
        glow,
        (center_x, center_y),
        int(radius * 2.2),
        magic_color,
        -1
    )

    glow = cv2.GaussianBlur(
        glow,
        (101, 101),
        0
    )

    frame[:] = cv2.addWeighted(
        frame,
        1.0,
        glow,
        0.35,
        0
    )


    # =====================================================
    # SECOND SOFT HALO
    # =====================================================

    glow2 = np.zeros_like(frame)

    cv2.circle(
        glow2,
        (center_x, center_y),
        int(radius * 1.4),
        magic_color,
        -1
    )

    glow2 = cv2.GaussianBlur(
        glow2,
        (51, 51),
        0
    )

    frame[:] = cv2.addWeighted(
        frame,
        1.0,
        glow2,
        0.3,
        0
    )


    # =====================================================
    # ELEGANT SINGLE ORBIT
    # =====================================================

    cv2.ellipse(
        frame,
        (center_x, center_y),
        (
            int(radius * 1.35),
            int(radius * 0.42)
        ),
        -15,
        0,
        360,
        (255, 255, 255),
        2,
        cv2.LINE_AA
    )


    # =====================================================
    # MAIN OUTER CIRCLE
    # =====================================================

    cv2.circle(
        frame,
        (center_x, center_y),
        radius,
        magic_color,
        2,
        cv2.LINE_AA
    )


    # =====================================================
    # INNER DARK GLASS CIRCLE
    # =====================================================

    overlay = frame.copy()

    cv2.circle(
        overlay,
        (center_x, center_y),
        int(radius * 0.92),
        (20, 15, 35),
        -1
    )

    frame[:] = cv2.addWeighted(
        frame,
        0.35,
        overlay,
        0.65,
        0
    )


    # =====================================================
    # INNER COLOUR GLOW
    # =====================================================

    inner_glow = np.zeros_like(frame)

    cv2.circle(
        inner_glow,
        (center_x, center_y),
        int(radius * 0.68),
        magic_color,
        -1
    )

    inner_glow = cv2.GaussianBlur(
        inner_glow,
        (31, 31),
        0
    )

    frame[:] = cv2.addWeighted(
        frame,
        1,
        inner_glow,
        0.45,
        0
    )


    # =====================================================
    # BRIGHT CORE
    # =====================================================

    cv2.circle(
        frame,
        (center_x, center_y),
        int(radius * 0.48),
        magic_color,
        -1
    )


    # =====================================================
    # SOFT WHITE CENTRE
    # =====================================================

    cv2.circle(
        frame,
        (center_x, center_y),
        int(radius * 0.18),
        (255, 255, 255),
        -1
    )


    # =====================================================
    # HIGHLIGHT
    # =====================================================

    highlight_x = int(
        center_x - radius * 0.25
    )

    highlight_y = int(
        center_y - radius * 0.25
    )

    cv2.circle(
        frame,
        (
            highlight_x,
            highlight_y
        ),
        max(
            3,
            int(radius * 0.09)
        ),
        (255, 255, 255),
        -1
    )


    # =====================================================
    # LETTER M
    # =====================================================

    font_scale = max(
        0.6,
        radius / 70
    )

    thickness = max(
        2,
        int(radius / 25)
    )

    text = "M"

    text_size = cv2.getTextSize(
        text,
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        thickness
    )[0]

    text_x = (
        center_x -
        text_size[0] // 2
    )

    text_y = (
        center_y +
        text_size[1] // 2
    )

    cv2.putText(
        frame,
        text,
        (
            text_x,
            text_y
        ),
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        (255, 255, 255),
        thickness,
        cv2.LINE_AA
    )


    # =====================================================
    # CONNECTION BETWEEN HANDS
    # =====================================================

    connection_layer = np.zeros_like(frame)

    cv2.line(
        connection_layer,
        (x1, y1),
        (x2, y2),
        magic_color,
        3,
        cv2.LINE_AA
    )

    connection_layer = cv2.GaussianBlur(
        connection_layer,
        (21, 21),
        0
    )

    frame[:] = cv2.addWeighted(
        frame,
        1,
        connection_layer,
        0.5,
        0
    )


    # Thin elegant line

    cv2.line(
        frame,
        (x1, y1),
        (x2, y2),
        magic_color,
        1,
        cv2.LINE_AA
    )


    # =====================================================
    # SMALL FLOATING SPARKLES
    # =====================================================

    for i in range(12):

        angle = (
            i * 30 +
            current_time * 12
        )

        angle = math.radians(angle)

        sparkle_distance = (
            radius * 1.45 +
            (i % 3) * 12
        )

        sx = int(
            center_x +
            math.cos(angle) *
            sparkle_distance
        )

        sy = int(
            center_y +
            math.sin(angle) *
            sparkle_distance
        )

        sparkle_size = (
            2 +
            (i % 3)
        )


        # Horizontal sparkle

        cv2.line(
            frame,
            (
                sx - sparkle_size,
                sy
            ),
            (
                sx + sparkle_size,
                sy
            ),
            (255, 255, 255),
            1,
            cv2.LINE_AA
        )


        # Vertical sparkle

        cv2.line(
            frame,
            (
                sx,
                sy - sparkle_size
            ),
            (
                sx,
                sy + sparkle_size
            ),
            (255, 255, 255),
            1,
            cv2.LINE_AA
        )


    # =====================================================
    # LEFT HAND GLOW
    # =====================================================

    cv2.circle(
        frame,
        (x1, y1),
        12,
        magic_color,
        2,
        cv2.LINE_AA
    )

    cv2.circle(
        frame,
        (x1, y1),
        4,
        (255, 255, 255),
        -1
    )


    # =====================================================
    # RIGHT HAND GLOW
    # =====================================================

    cv2.circle(
        frame,
        (x2, y2),
        12,
        magic_color,
        2,
        cv2.LINE_AA
    )

    cv2.circle(
        frame,
        (x2, y2),
        4,
        (255, 255, 255),
        -1
    )


    return frame


# =========================================================
# MAIN LOOP
# =========================================================

while True:

    success, frame = cap.read()

    if not success:
        print("Could not read camera.")
        break


    # -----------------------------------------------------
    # MIRROR CAMERA
    # -----------------------------------------------------

    frame = cv2.flip(
        frame,
        1
    )


    # -----------------------------------------------------
    # CREATE CANVAS
    # -----------------------------------------------------

    if canvas is None:

        canvas = np.zeros_like(
            frame
        )


    # -----------------------------------------------------
    # MEDIAPIPE
    # -----------------------------------------------------

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    results = hands.process(
        rgb
    )


    # =====================================================
    # HAND DETECTION
    # =====================================================

    if results.multi_hand_landmarks:

        h, w, _ = frame.shape


        # -------------------------------------------------
        # DRAW HAND LANDMARKS
        # -------------------------------------------------

        for hand in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )


        # =================================================
        # MAGIC MODE
        # =================================================

        if mode == "MAGIC":

            if len(
                results.multi_hand_landmarks
            ) >= 2:

                hand1 = (
                    results.multi_hand_landmarks[0]
                )

                hand2 = (
                    results.multi_hand_landmarks[1]
                )


                # -----------------------------------------
                # FIRST INDEX FINGER
                # -----------------------------------------

                finger1 = hand1.landmark[
                    mp_hands.HandLandmark.INDEX_FINGER_TIP
                ]


                # -----------------------------------------
                # SECOND INDEX FINGER
                # -----------------------------------------

                finger2 = hand2.landmark[
                    mp_hands.HandLandmark.INDEX_FINGER_TIP
                ]


                x1 = int(
                    finger1.x * w
                )

                y1 = int(
                    finger1.y * h
                )

                x2 = int(
                    finger2.x * w
                )

                y2 = int(
                    finger2.y * h
                )


                # -----------------------------------------
                # MAGIC BALL
                # -----------------------------------------

                frame = draw_magic_ball(
                    frame,
                    x1,
                    y1,
                    x2,
                    y2
                )


            else:

                # -----------------------------------------
                # SHOW MESSAGE
                # -----------------------------------------

                cv2.putText(
                    frame,
                    "SHOW BOTH HANDS",
                    (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2,
                    cv2.LINE_AA
                )


        # =================================================
        # NORMAL DRAW / EMOJI MODE
        # =================================================

        else:

            hand = (
                results.multi_hand_landmarks[0]
            )


            # ---------------------------------------------
            # INDEX FINGER
            # ---------------------------------------------

            index_tip = hand.landmark[
                mp_hands.HandLandmark.INDEX_FINGER_TIP
            ]

            x = int(
                index_tip.x * w
            )

            y = int(
                index_tip.y * h
            )


            # =================================================
            # DRAW MODE
            # =================================================

            if mode == "DRAW":

                if (
                    prev_x is not None
                    and
                    prev_y is not None
                ):

                    cv2.line(
                        canvas,
                        (
                            prev_x,
                            prev_y
                        ),
                        (
                            x,
                            y
                        ),
                        color,
                        brush_size,
                        cv2.LINE_AA
                    )


                prev_x = x
                prev_y = y


            # =================================================
            # EMOJI MODE
            # =================================================

            elif mode == "EMOJI":

                current_tick = (
                    cv2.getTickCount()
                )

                elapsed = (
                    current_tick -
                    last_emoji_time
                ) / cv2.getTickFrequency()


                if elapsed > 0.15:

                    canvas = draw_emoji(
                        canvas,
                        current_emoji,
                        x,
                        y
                    )

                    last_emoji_time = (
                        current_tick
                    )


            # ---------------------------------------------
            # FINGER POINTER
            # ---------------------------------------------

            cv2.circle(
                frame,
                (x, y),
                8,
                color,
                -1
            )


    else:

        prev_x = None
        prev_y = None


    # =====================================================
    # COMBINE CAMERA + CANVAS
    # =====================================================

    output = cv2.addWeighted(
        frame,
        1,
        canvas,
        1,
        0
    )


    # =====================================================
    # TOP INFORMATION
    # =====================================================

    cv2.rectangle(
        output,
        (0, 0),
        (500, 85),
        (20, 20, 20),
        -1
    )


    cv2.putText(
        output,
        "AIR CANVAS",
        (15, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2,
        cv2.LINE_AA
    )


    cv2.putText(
        output,
        "MODE: " + mode,
        (15, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        color,
        2,
        cv2.LINE_AA
    )


    # =====================================================
    # BOTTOM CONTROLS
    # =====================================================

    height = output.shape[0]

    cv2.rectangle(
        output,
        (
            0,
            height - 65
        ),
        (
            output.shape[1],
            height
        ),
        (20, 20, 20),
        -1
    )


    cv2.putText(
        output,
        "R G B Y P O C W = COLORS",
        (
            10,
            height - 38
        ),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (255, 255, 255),
        1,
        cv2.LINE_AA
    )


    cv2.putText(
        output,
        "1-6 = EMOJI    M = MAGIC    SPACE = CLEAR    Q = EXIT",
        (
            10,
            height - 13
        ),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.42,
        (255, 255, 255),
        1,
        cv2.LINE_AA
    )


    # =====================================================
    # DISPLAY
    # =====================================================

    cv2.imshow(
        "Air Canvas",
        output
    )


    # =====================================================
    # KEYBOARD CONTROLS
    # =====================================================

    key = cv2.waitKey(1) & 0xFF


    # -----------------------------------------------------
    # QUIT
    # -----------------------------------------------------

    if key == ord('q'):

        break


    # -----------------------------------------------------
    # CLEAR CANVAS
    # -----------------------------------------------------

    elif key == 32:

        canvas = np.zeros_like(
            frame
        )


    # -----------------------------------------------------
    # COLOURS
    # -----------------------------------------------------

    elif key in colors:

        color = colors[key]

        mode = "DRAW"

        prev_x = None
        prev_y = None


    # -----------------------------------------------------
    # EMOJIS
    # -----------------------------------------------------

    elif key in emojis:

        current_emoji = emojis[key]

        mode = "EMOJI"

        prev_x = None
        prev_y = None


    # -----------------------------------------------------
    # MAGIC BALL
    # -----------------------------------------------------

    elif key == ord('m'):

        mode = "MAGIC"

        prev_x = None
        prev_y = None


# =========================================================
# CLOSE EVERYTHING
# =========================================================

cap.release()

cv2.destroyAllWindows()