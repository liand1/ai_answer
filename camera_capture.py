import cv2


def capture_image(output_path="capture.jpg", camera_id=0):
    """Capture one frame from the default camera and save it to a file."""
    cap = cv2.VideoCapture(camera_id)
    if not cap.isOpened():
        raise RuntimeError("无法打开摄像头，请检查设备并确认权限。")

    ret, frame = cap.read()
    cap.release()
    if not ret or frame is None:
        raise RuntimeError("从摄像头读取图像失败。")

    cv2.imwrite(output_path, frame)
    return output_path


if __name__ == "__main__":
    path = capture_image()
    print(f"已保存照片: {path}")
