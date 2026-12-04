# Letterboxing - resizes and pads image while preserving aspect ratio

import cv2
import numpy as np


def letterbox(image, target_size=(640, 640), color=(114, 114, 114)):
    """Resize and pad image while preserving aspect ratio

    Args:
        image: Input image
        target_size: Desired output size (width, height)
        color: Padding color BGR

    Returns:
        Resized and padded image.
    """
    original_height, original_width = image.shape[:2]
    target_width, target_height = target_size

    # Calculate scaling factor
    s = min(target_width / original_width, target_height / original_height)
    new_width = int(original_width * s)
    new_height = int(original_height * s)

    # Resize the image
    resized_image = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_LINEAR)

    # Create a new image with the target size and fill it with the padding color
    padded_image = cv2.copyMakeBorder(
        resized_image,
        top=(target_height - new_height) // 2,
        bottom=(target_height - new_height + 1) // 2,
        left=(target_width - new_width) // 2,
        right=(target_width - new_width + 1) // 2,
        borderType=cv2.BORDER_CONSTANT,
        value=color
    )

    return padded_image

