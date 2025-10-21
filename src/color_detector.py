# -*- coding: utf-8 -*-
import cv2
from .utils import apply_ranges

class ColorDetector:
    def __init__(self, color_ranges, use_roi=False, roi=None, min_area=1500):
        self.color_ranges = color_ranges
        self.use_roi = use_roi
        self.roi = roi
        self.min_area = min_area

    def preprocess(self, frame):
        blurred = cv2.GaussianBlur(frame, (5,5), 0)
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
        return hsv

    def classify(self, frame):
        hsv = self.preprocess(frame)
        if self.use_roi and self.roi:
            x, y, w, h = self.roi
            hsv_roi = hsv[y:y+h, x:x+w]
        else:
            hsv_roi = hsv

        best_color, best_area = None, 0
        for color, ranges in self.color_ranges.items():
            area = apply_ranges(hsv_roi, ranges)
            if area > best_area:
                best_area = area
                best_color = color

        if best_area >= self.min_area:
            return best_color, best_area
        return None, 0
