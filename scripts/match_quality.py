import cv2
import numpy as np

extra = cv2.imread('assets/products/phone-cover-with-built-in-lip-balm-holder-copy-copy-6/extra/03_extra.webp')
qual = cv2.imread('assets/products/phone-cover-with-built-in-lip-balm-holder-copy-copy-6/showcase/03_quality.webp')

# Extra is 1024x1024, Qual is 1254x1254
# Find keypoint match using SIFT or ORB
orb = cv2.ORB_create(1000)
kp1, des1 = orb.detectAndCompute(extra, None)
kp2, des2 = orb.detectAndCompute(qual, None)

bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = bf.match(des1, des2)
matches = sorted(matches, key=lambda x: x.distance)

print(f"Total ORB matches: {len(matches)}")
if len(matches) > 10:
    src_pts = np.float32([kp1[m.queryIdx].pt for m in matches[:50]]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp2[m.trainIdx].pt for m in matches[:50]]).reshape(-1, 1, 2)
    H, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
    print("Homography found! Inliers:", np.sum(mask))
else:
    print("Not enough matches")
