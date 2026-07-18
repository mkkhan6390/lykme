from main.analyzers.blur import BlurAnalyzer
from main.analyzers.brightness import BrightnessAnalyzer
from main.analyzers.face_size import FaceSizeAnalyzer
from main.analyzers.occlusion import OcclusionAnalyzer
from main.analyzers.pose import PoseAnalyzer
from main.pipeline.base import PipelineStage
from main.pipeline.context import PipelineContext


class QualityStage(PipelineStage):
    """Run independent quality analyzers for the selected face."""

    def __init__(self) -> None:
        self.blur = BlurAnalyzer()
        self.brightness = BrightnessAnalyzer()
        self.face_size = FaceSizeAnalyzer()
        self.pose = PoseAnalyzer()
        self.occlusion = OcclusionAnalyzer()

    def process(self, context: PipelineContext) -> PipelineContext:
        if context.image is None or context.selected_face is None:
            return context.reject("INVALID_IMAGE", "Face quality cannot be analyzed.")

        image = context.image
        face = context.selected_face

        blur_score = self.blur.score(image)
        brightness_score = self.brightness.score(image)
        face_size_score = self.face_size.score(face.bbox, image)
        pose_score = self.pose.score(getattr(face, "pose", None))
        occlusion_score = self.occlusion.score(getattr(face, "kps", None))

        quality = {
            "blur": blur_score,
            "brightness": brightness_score,
            "face_size": face_size_score,
            "pose": pose_score,
            "occlusion": occlusion_score,
        }

        context.data["quality"] = quality
        context.data["quality_score"] = round(
            min(
                blur_score / 300.0,
                1.0,
            )
            * 0.25
            + min(brightness_score / 180.0, 1.0) * 0.20
            + min(face_size_score / 0.12, 1.0) * 0.25
            + pose_score * 0.15
            + occlusion_score * 0.15,
            4,
        )

        # if not self.blur.is_acceptable(blur_score):
        #     return context.reject("BLURRY", "Image is too blurry.")

        if not self.brightness.is_acceptable(brightness_score):
            code = "LOW_BRIGHTNESS" if brightness_score < 60.0 else "HIGH_BRIGHTNESS"
            return context.reject(code, "Image lighting is outside the acceptable range.")

        if not self.face_size.is_acceptable(face_size_score):
            return context.reject("FACE_TOO_SMALL", "The face is too small in the image.")

        if not self.pose.is_acceptable(getattr(face, "pose", None)):
            return context.reject("HIGH_ROTATION", "The face is rotated too far.")

        if not self.occlusion.is_acceptable(occlusion_score):
            return context.reject("LOW_QUALITY", "Facial landmarks are not clearly visible.")

        return context
