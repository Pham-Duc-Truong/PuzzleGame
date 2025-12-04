import cv2
import numpy as np

def split_image(path, N):
    img = cv2.imread(path)
    if img is None:
        raise FileNotFoundError(f"Không tìm thấy {path}")

    # Resize về chuẩn 480
    img = cv2.resize(img, (480, 480))
    h, w = img.shape[:2]

    # Tile size chia đúng 480
    tile_h = h // N
    tile_w = w // N

    tiles = []
    for r in range(N):
        for c in range(N):
            tiles.append(
                img[r*tile_h:(r+1)*tile_h, c*tile_w:(c+1)*tile_w].copy()
            )

    return tiles

def state_to_image(state, tiles, N, highlight_idx=None):
    h, w = tiles[0].shape[:2]
    img = np.zeros((h*N, w*N, 3), np.uint8)

    for i, v in enumerate(state):
        r, c = divmod(i, N)
        if v != 0:
            img[r*h:(r+1)*h, c*w:(c+1)*w] = tiles[v]

    if highlight_idx is not None:
        r, c = divmod(highlight_idx, N)
        cv2.rectangle(
            img,
            (c*w, r*h),
            (c*w + w - 1, r*h + h - 1),
            (0, 0, 255), 5
        )

    return img
