import cv2


def check_blur(image_bgr, threshold=10.0):
    """
    Detect whether an image is blurry using
    Variance of Laplacian.
    """

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    blur_score = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    is_blurry = bool(blur_score < threshold)

    return {
        "blur_score": round(float(blur_score), 2),
        "is_blurry": is_blurry
    }
def check_brightness(image_bgr):
    
    """
    Check image brightness using grayscale mean intensity.
    """

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    brightness = gray.mean()

    too_dark = bool(brightness < 50)

    too_bright = bool(brightness > 210)

    return {
        "brightness": round(float(brightness), 2),
        "too_dark": too_dark,
        "too_bright": too_bright
    }
def check_glare(image_bgr):
    """
    Check whether the image contains excessive glare.
    """

    # Convert image to grayscale
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Count pixels with intensity greater than 240
    glare_pixels = (gray > 240).sum()

    # Total number of pixels
    total_pixels = gray.size

    # Calculate glare fraction
    glare_fraction = glare_pixels / total_pixels

    # Determine if glare exceeds threshold (5%)
    has_glare = bool(glare_fraction > 0.05)

    return {
        "has_glare": has_glare,
        "glare_fraction": round(float(glare_fraction), 4)
    }
def check_roi_completeness(image_bgr):
    """
    Check whether the finger occupies
    enough area in the image.
    """

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    # Simple binary threshold
    _, thresh = cv2.threshold(
        gray,
        60,
        255,
        cv2.THRESH_BINARY
    )

    # Count white pixels
    finger_pixels = cv2.countNonZero(thresh)

    # Total pixels
    total_pixels = thresh.shape[0] * thresh.shape[1]

    roi_fraction = finger_pixels / total_pixels

    roi_complete = bool(roi_fraction > 0.15)

    return {
        "roi_fraction": round(float(roi_fraction), 4),
        "roi_complete": roi_complete
    }
def check_ridge_clarity(image_bgr):
    """
    Measure fingerprint ridge clarity using
    a Gabor filter.
    """

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

    kernel = cv2.getGaborKernel(
        (21, 21),   # Kernel size
        5,          # Sigma
        0,          # Orientation
        10,         # Wavelength
        0.5,        # Aspect ratio
        0,
        ktype=cv2.CV_32F
    )

    filtered = cv2.filter2D(gray, cv2.CV_8UC3, kernel)

    ridge_score = filtered.var()

    ridges_clear = bool(ridge_score > 100)

    return {
        "ridge_score": round(float(ridge_score), 2),
        "ridges_clear": ridges_clear
    }

def quality_gate(image_path):
    """
    Master quality assessment function.
    """

    image = cv2.imread(image_path)

    if image is None:
        return {
            "passed": False,
            "error": "Image not found."
        }

    blur = check_blur(image)
    brightness = check_brightness(image)
    glare = check_glare(image)
    roi = check_roi_completeness(image)
    ridge = check_ridge_clarity(image)

    score = 0

    if not blur["is_blurry"]:
        score += 20

    if not brightness["too_dark"] and not brightness["too_bright"]:
        score += 20

    if not glare["has_glare"]:
        score += 20

    if roi["roi_complete"]:
        score += 20

    if ridge["ridges_clear"]:
        score += 20

    passed = score >= 60

    if blur["is_blurry"]:
        guidance = "Image is blurry. Hold your finger steady and recapture."

    elif brightness["too_dark"]:
        guidance = "Image is too dark. Increase lighting."

    elif brightness["too_bright"]:
        guidance = "Image is overexposed. Reduce lighting."

    elif glare["has_glare"]:
        guidance = "Glare detected. Avoid direct light on the finger."

    elif not roi["roi_complete"]:
        guidance = "Place your finger closer to the camera."

    elif not ridge["ridges_clear"]:
        guidance = "Fingerprint ridges are unclear. Capture again."

    else:
        guidance = "Good capture - Ready for processing."

    return {
        "passed": passed,
        "composite_score": score,
        "blur": blur,
        "brightness": brightness,
        "glare": glare,
        "roi": roi,
        "ridge": ridge,
        "guidance": guidance
    }


if __name__ == "__main__":

    image_path = "images/good/good1.jpg"

    result = quality_gate(image_path)

    print("\n========== QUALITY REPORT ==========\n")

    for key, value in result.items():
        print(f"{key}: {value}")