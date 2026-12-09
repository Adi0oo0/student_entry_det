import detector as dt
import numpy as np
from camera import Camera


def _build_camera_matrix(width:int, height:int) -> np.ndarray:
    """
    returns (3, 3) float64 matrix
    [fx, 0, cx]
    [0, fy, cy]
    [0, 0, 1]
    """

    return np.array(
        [
            [float(width), 0, width/2.0], 
            [0, float(width), height/2.0], 
            [0, 0, 1]
        ], 
        dtype=np.float64
    )

def _get_model_points_5() -> np.ndarray:
    return np.array(
        [
            [-30.0, -30.0, -30.0],      # left eye
            [30.0, -30.0, -30.0],       # right eye
            [0.0, 0.0, 0.0],            # nose tip
            [-25.0, 30.0, -25.0],       # left mouth corner
            [25.0, 30.0, -25.0],        # right mouth corner
        ],
        dtype=np.float64,
    )
        
def landmarks_2d(face):
    """
    dt.detect(frame) -> faces

    landmarks -> shape(5, 2) for one face
    """

    return np.array(
        [
            (tx, ty) for tx, ty in face["landmarks"]
        ],
           dtype=np.float64
    ).reshape(5, 2)


