# -*- coding: utf-8 -*-
import cv2
import numpy as np

def largest_contour(mask):
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cnts:
        return None, 0
    c = max(cnts, key=cv2.contourArea)
    return c, cv2.contourArea(c)

def apply_ranges(hsv, ranges):
    total_area = 0
    for lower, upper in ranges:
        lower = np.array(lower, dtype=np.uint8)
        upper = np.array(upper, dtype=np.uint8)
        mask = cv2.inRange(hsv, lower, upper)
        # Morfología para limpiar ruido
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5,5), np.uint8))
        _, area = largest_contour(mask)
        total_area += area
    return total_area
