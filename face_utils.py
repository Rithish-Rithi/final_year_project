import numpy as np
import cv2
import pickle
from insightface.app import FaceAnalysis

# Initialize once
_app = FaceAnalysis(name="buffalo_l")
_app.prepare(ctx_id=0, det_size=(640, 640))

def encode_face_from_bgr(bgr_img):
    """
    Returns normalized embedding (np.ndarray) if exactly 1 face, else None
    """
    if bgr_img is None:
        return None
    rgb = cv2.cvtColor(bgr_img, cv2.COLOR_BGR2RGB)
    faces = _app.get(rgb)
    if len(faces) != 1:
        return None
    emb = faces[0].embedding.astype(np.float32)
    emb = emb / (np.linalg.norm(emb) + 1e-9)
    return emb

def dumps_emb(emb: np.ndarray) -> bytes:
    return pickle.dumps(emb)

def loads_emb(blob: bytes):
    return pickle.loads(blob) if blob else None

def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    a = a / (np.linalg.norm(a) + 1e-9)
    b = b / (np.linalg.norm(b) + 1e-9)
    return float(np.dot(a, b))

def match_face(known_emb: np.ndarray, new_emb: np.ndarray, sim_threshold: float = 0.45):
    """
    Returns (ok, similarity)
    similarity near 1.0 means same person.
    """
    sim = cosine_sim(known_emb, new_emb)
    return (sim >= sim_threshold), sim