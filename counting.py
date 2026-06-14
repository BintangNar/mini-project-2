import os
import cv2
import matplotlib.pyplot as plt
import numpy as np


def main():
    os.makedirs('output/steps', exist_ok=True)

    img = cv2.imread('source/parking_ori.jpg')
    if img is None:
        print(f"Error: Gambar tidak ditemukan")
        return

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    cv2.imwrite('output/steps/1_original.png', img)

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    value_channel = hsv[:, :, 2]
    cv2.imwrite('output/steps/2_value_channel.png', value_channel)

    blurred = cv2.GaussianBlur(value_channel, (5, 5), 0)
    cv2.imwrite('output/steps/3_blurred.png', blurred)

    top_hat_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (21, 21))
    top_hat = cv2.morphologyEx(blurred, cv2.MORPH_TOPHAT, top_hat_kernel)
    cv2.imwrite('output/steps/4_top_hat.png', top_hat)

    _, binary = cv2.threshold(top_hat, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    open_kernel = np.ones((3, 3), np.uint8)
    close_kernel = np.ones((7, 7), np.uint8)
    morphed = cv2.morphologyEx(binary, cv2.MORPH_OPEN, open_kernel, iterations=1)
    morphed = cv2.morphologyEx(morphed, cv2.MORPH_CLOSE, close_kernel, iterations=2)
    cv2.imwrite('output/steps/5_morphology.png', morphed)

    num_labels, _, stats, _ = cv2.connectedComponentsWithStats(morphed, connectivity=8)

    result_img = img_rgb.copy()
    car_count = 0

    for label in range(1, num_labels):
        x, y, w, h, area = stats[label]
        aspect_ratio = float(w) / h if h else 0.0

        if 800 < area < 90000 and 0.35 < aspect_ratio < 3.5:
            car_count += 1
            cv2.rectangle(result_img, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(result_img, str(car_count), (x, y - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1, cv2.LINE_AA)

    cv2.imwrite('output/result.png', cv2.cvtColor(result_img, cv2.COLOR_RGB2BGR))
    print(f"Total mobil yang terdeteksi: {car_count}")

    fig, axes = plt.subplots(2, 3, figsize=(15, 7.5))
    
    axes[0, 0].imshow(img_rgb)
    axes[0, 0].set_title('Original')
    axes[0, 0].axis('off')

    axes[0, 1].imshow(value_channel, cmap='gray')
    axes[0, 1].set_title('Value Channel')
    axes[0, 1].axis('off')

    axes[0, 2].imshow(blurred, cmap='gray')
    axes[0, 2].set_title('Gaussian Blur')
    axes[0, 2].axis('off')

    axes[1, 0].imshow(top_hat, cmap='gray')
    axes[1, 0].set_title('Top Hat')
    axes[1, 0].axis('off')

    axes[1, 1].imshow(morphed, cmap='gray')
    axes[1, 1].set_title('Morphology')
    axes[1, 1].axis('off')

    axes[1, 2].imshow(result_img)
    axes[1, 2].set_title('Result')
    axes[1, 2].axis('off')

    plt.tight_layout()
    
    fig.savefig('output/result_visual.png', dpi=200, bbox_inches='tight')
    
    plt.show()
    plt.close(fig)


if __name__ == '__main__':
    main()