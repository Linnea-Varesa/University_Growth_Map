# -*- coding: utf-8 -*-
"""
把「菲林斯Q版待机1.mp4」处理成 FAB 悬浮头像可用的循环透明素材：
  assets/flins-idle.webp  动画 WebP（带 alpha，静音，无限循环）
  assets/flins-idle.png   首帧透明静态图（poster / 兜底）

抠像思路：卡片背景为中性浅灰(≈241)。先从四角 flood fill 连通背景，
再用「中性 + 接近浅灰」兜底补洞；alpha 高斯羽化后统一画布裁剪、缩放。
逐帧处理，避免呼吸起伏导致人物在固定画布里跳动。
待机动画降到 15fps，兼顾流畅度与体积。
"""
import os, sys
import numpy as np
import cv2
import imageio.v2 as iio
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = r'C:\Users\于抒江\Desktop\菲林斯Q版待机1.mp4'
ASSETS = os.path.join(ROOT, 'assets')
os.makedirs(ASSETS, exist_ok=True)

# 卡片（去掉左右黑边后）在原帧中的列区间
CX0, CX1 = 593, 1326
# 统一画布（卡片相对坐标）：包住全身 + 边距
BOX = dict(x0=70, y0=72, x1=718, y1=1020)
OUT_W, OUT_H = 144, 212
SRC_FPS = 30
DST_FPS = 15
FRAME_STEP = SRC_FPS // DST_FPS
DURATION_MS = 1000 // DST_FPS

def key_frame(card):
    h, w = card.shape[:2]
    rgb = card.astype(np.int16)
    neutral = (rgb.max(axis=2) - rgb.min(axis=2)) < 12
    near = (np.abs(rgb - 241).max(axis=2) < 24)
    cand = (neutral & near).astype(np.uint8)
    # 只保留与图像边界连通的候选背景，避免渗入人物内部浅色块
    n, labels = cv2.connectedComponents(cand, connectivity=4)
    border = set(np.unique(np.concatenate(
        [labels[0, :], labels[-1, :], labels[:, 0], labels[:, -1]])))
    bg = np.isin(labels, list(border))
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0.8)
    return alpha

def main():
    reader = iio.get_reader(SRC)
    frames = [fr for fr in reader]
    reader.close()
    print('source frames:', len(frames))

    x0, y0, x1, y1 = BOX['x0'], BOX['y0'], BOX['x1'], BOX['y1']
    rgba_list = []
    for i, fr in enumerate(frames):
        if i % FRAME_STEP != 0:
            continue
        card = fr[:, CX0:CX1 + 1]
        alpha = key_frame(card)
        rgba = cv2.cvtColor(card, cv2.COLOR_RGB2RGBA)
        rgba[:, :, 3] = alpha
        crop = rgba[y0:y1, x0:x1]
        crop = cv2.resize(crop, (OUT_W, OUT_H), interpolation=cv2.INTER_AREA)
        rgba_list.append(Image.fromarray(crop))
    print('export frames:', len(rgba_list))

    # poster：首帧透明 PNG
    rgba_list[0].save(os.path.join(ASSETS, 'flins-idle.png'))

    # 动画 WebP（带 alpha，无限循环）
    webp = os.path.join(ASSETS, 'flins-idle.webp')
    rgba_list[0].save(
        webp, save_all=True, append_images=rgba_list[1:],
        duration=DURATION_MS, loop=0, quality=78, lossless=False, method=6,
    )
    print('webp bytes:', os.path.getsize(webp),
          'png bytes:', os.path.getsize(os.path.join(ASSETS, 'flins-idle.png')))

if __name__ == '__main__':
    main()
