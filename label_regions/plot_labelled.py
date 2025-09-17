from label_regions.label_regions import medial_point
import numpy as np
from typing import Iterable
import matplotlib.pyplot as plt


'''
    Plot each segmentation region with it's ID overlayed on it
'''
def plot_labelled(segmentation:np.ndarray,label_points:Iterable,ax = None):
    if not ax:
        _,ax = plt.subplots()
    ax.imshow(segmentation)
    for (x,y), s in label_points:
        ax.text(y,x,str(s),backgroundcolor = "white")


