from insightface.app import FaceAnalysis

from main.models.base_detector import FaceDetector


class InsightFaceDetector(FaceDetector):

    def __init__(self):

        self.app = FaceAnalysis(
            name="buffalo_l"
        )

        self.app.prepare(
            ctx_id=0,
            det_size=(640,640),
        )

    def detect(
        self,
        image,
    ):

        return self.app.get(image)
