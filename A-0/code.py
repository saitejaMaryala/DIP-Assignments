# type: ignore

import cv2
import numpy as np

# Load an image using OpenCV -------------------------------------------------------
# img_path = './images/lion1.jpg'

# img = cv2.imread(img_path)
# if img is None:
#     raise ValueError(f"Image not found at {img_path}")

# print(f"Image shape: {img.shape}")
# print(f"Image dtype: {img.dtype}")

# Writing an array to an image file ----------------------------------------------------------

# Create a random image and save it in RGB format
# rand_img = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
# cv2.imwrite('./images/random_image.jpg', rand_img)

# Create a random grayscale image and save it
# rand_gray_img = np.random.randint(0, 256, (100, 100), dtype=np.uint8)
# cv2.imwrite('./images/random_gray_image.jpg', rand_gray_img)

# Change brightness of the image -------------------------------------------------------------

# img_path = './images/lion1.jpg'
# img = cv2.imread(img_path)
# img = img.astype(np.float32)  # Convert to float32 for brightness adjustment
# if img is None:
#     raise ValueError(f"Image not found at {img_path}")

# alpha = 50
# img = img + alpha
# img = np.clip(img, 0, 255).astype(np.uint8)
# cv2.imwrite('./images/lion1_brightened.jpg', img)


# Change contrast of the image -------------------------------------------------------------
# img_path = './images/seedsgray.jpg'
# img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
# if img is None:
#     raise ValueError(f"Image not found at {img_path}")

# img = img.astype(np.float32)

# alow = np.min(img)
# ahigh = np.max(img)
# amin = 0
# amax = 255

# print(f"low: {alow}, high: {ahigh}, min: {amin}, max: {amax}")

# img = amin + (img - alow) * (amax - amin) / (ahigh - alow)
# img = np.clip(img, amin, amax).astype(np.uint8)


# print(f"min: {np.min(img)}, max: {np.max(img)}")

# cv2.imwrite('./images/seedsgray_contrasted.jpg', img)



# Change a colour image to grayscale ------------------------------------------------------------

img_path = './images/color2.jpg'
img = cv2.imread(img_path)
if img is None:
    raise ValueError(f"Image not found at {img_path}")

# Perceptual Weighted Method ----
# alpha = 0.114
# beta = 0.587
# gamma = 0.299
# img_gray = alpha*img[:,:,0] + beta*img[:,:,1] + gamma * img[:,:,2]


# # Average Method    ----
# img_gray = (img[:,:,0] + img[:,:,1] + img[:,:,2])/3

# # Channel Extraction Method   ----
channel = 2
# img_gray = img[:,:,channel]


# img_gray = np.clip(img_gray, 0, 255).astype(np.uint8)
# cv2.imwrite('./images/color2_gray_channel.jpg', img_gray)


# Change a grayscale image to colour ------------------------------------------------------------
# img_path = './images/color2_gray_percept.jpg'
# img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
# if img is None:
#     raise ValueError(f"Image not found at {img_path}")

# # #pseudo colouring
# def pseudo_coloring(gray_value):
#     b,g,r = 0, 0, 0
#     if gray_value <= 0:
#         b = 0
#         g = 0
#         r = 0
#     elif gray_value < 85:
#         ratio = gray_value / 85
#         b = int(255 * ratio)
#         g = int(255 * (1 - ratio))
#         r = 0
#     elif gray_value < 170:
#         ratio = (gray_value - 85) / 85
#         b = int(255 * (1 - ratio))
#         g = 0
#         r = int(255 * ratio)
#     elif gray_value < 250:
#         ratio = (gray_value - 170) / 80
#         b = 0
#         g = int(255 * ratio)
#         r = int(255 * (1 - ratio))
#     else:
#         b = 255
#         g = 255
#         r = 255
#     return [b,g,r]

# img_colored = np.zeros((img.shape[0], img.shape[1], 3), dtype=np.uint8)
# for i in range(img.shape[0]):
#     for j in range(img.shape[1]):
#         gray_value = img[i,j]
#         img_colored[i,j] = pseudo_coloring(gray_value)
# img_colored = img_colored.astype(np.uint8)
# cv2.imwrite('./images/color2_gray_percept_colored.jpg', img_colored)

# green background replacement ------------------------------------------------------------
# bg_path = './images/lion1.jpg'
# fg_path = './images/green_bg1.webp'

# bg = cv2.imread(bg_path)
# fg = cv2.imread(fg_path).astype(np.float32)

# print(f"Background shape: {bg.shape}, dtype: {bg.dtype}")
# print(f"Foreground shape: {fg.shape}, dtype: {fg.dtype}")

# # Resize background to match foreground
# bg_resized = cv2.resize(bg, (fg.shape[1], fg.shape[0])).astype(np.float32)
# cv2.imwrite('./images/lion1_resized.jpg', bg_resized.astype(np.uint8))
# print(f"Resized Background shape: {bg_resized.shape}, dtype: {bg_resized.dtype}")

# mask = np.zeros(fg.shape[:2], dtype=np.float32)

# for i in range(fg.shape[0]):
#     for j in range(fg.shape[1]):
#         b,g,r = fg[i,j]
#         if g > 150 and g > r + 40  and g > b + 40:
#             mask[i,j] = 255
#         else:
#             # print(f"Masking foreground at ({i}, {j})")
#             mask[i,j] = 0

# mask = mask.astype(np.uint8)
# print(f"Mask shape: {mask.shape}, dtype: {mask.dtype}")
# cv2.imwrite('./images/mask.jpg', mask)

# mask = mask.astype(np.float32)

# # Apply the mask to the background
# for i in range(mask.shape[0]):
#     for j in range(mask.shape[1]):
#         if mask[i,j] == 0:
#             bg_resized[i,j] = fg[i,j]

# bg_resized = bg_resized.astype(np.uint8)
# cv2.imwrite('./images/lion1_green_bg_replaced.jpg', bg_resized)

# reading images from a video and writing it back to a video file ------------------------------------------------------------
# cap = cv2.VideoCapture("./videos/tomi.mp4")

# out = cv2.VideoWriter('./videos/tomi_out.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30, (int(cap.get(3)), int(cap.get(4))))
# if not cap.isOpened():
#     raise ValueError("Could not open video device")
# while True:
#     ret,frame = cap.read()

#     if not ret:
#         print("End of video stream")
#         break

#     out.write(frame)
    
# cap.release()
# out.release()

# Create a 1 second transition video (fade, slide, any other) from one image to another---------------------

img1 = cv2.imread('./images/lion1.jpg')
img2 = cv2.imread('./images/color2.jpg')

if img1 is None or img2 is None:
    raise ValueError("One or both images not found")

img2_resized = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
traisition_frames = []
num_frames = 30  # Number of frames for the transition

# fade  ----

# for i in range(num_frames):
#     alpha = i / (num_frames-1)
#     frame = img1 * (1 - alpha) + img2_resized * alpha
#     frame = np.clip(frame, 0, 255).astype(np.uint8)
#     traisition_frames.append(frame)
# print(f"Transition frames created: {len(traisition_frames)}")

#slide from img1 to img2 ---

for i in range(num_frames+1):
    cols = int((i/num_frames) * img1.shape[1])
    
    frame = np.hstack((img1[:, :cols,:], img2_resized[:, cols:,:]))
    traisition_frames.append(frame)

cnt = 0
# Write the transition frames to a video file
out = cv2.VideoWriter('./videos/transition_slide.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30, (img1.shape[1], img1.shape[0]))
for frame in traisition_frames:
    print(f"Writing frame {cnt+1}/{len(traisition_frames)}")
    cnt += 1
    out.write(frame)
out.release()
print("Transition video created successfully.")

