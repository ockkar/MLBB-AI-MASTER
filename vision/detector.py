import cv2

def analyze_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return "Image not found"

    height, width = image.shape[:2]

    return {
        "width": width,
        "height": height,
        "status": "Image loaded successfully"
    }

if __name__ == "__main__":
    print("MLBB Vision AI started")
