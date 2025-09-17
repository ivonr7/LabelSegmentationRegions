import pandas as pd
import numpy as np
from scipy.ndimage import binary_fill_holes,binary_dilation
from skimage.morphology import skeletonize
from typing import Iterable


'''
    Implements custom label placement algorithm based
    on segmentation regions

'''
def medial_point(seg:np.ndarray,ids:Iterable,padding:int = 5):
    for domain in ids:
        if domain == 0: continue # Background
        region = binary_fill_holes(seg == domain)
        medial = skeletonize(region)
        outside = np.logical_not(region)
        outside = binary_dilation(
            outside,
            footprint=np.ones(
                shape=(padding,padding)
            )
        )
        candidates = np.logical_not(outside) * medial
        candidate_points = np.column_stack(np.where(candidates))
        index = int(np.random.uniform(low=0, high = candidate_points.shape[0]))

        yield candidate_points[index,:],domain

