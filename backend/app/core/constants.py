from enum import Enum


class InsuranceType(str, Enum):
    HEALTH = "health"
    LIFE = "life"
    AUTO = "auto"
    HOME = "home"
    TRAVEL = "travel"


class CampaignStatus(str, Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"


class ImageStyle(str, Enum):
    REALISTIC = "realistic"
    ILLUSTRATION = "illustration"
    MINIMALIST = "minimalist"
    PROFESSIONAL = "professional"


class CreativeFormat(str, Enum):
    SOCIAL_MEDIA_POST = "social_media_post"
    BANNER = "banner"
    EMAIL_HEADER = "email_header"
    LANDING_PAGE = "landing_page"


MAX_IMAGE_SIZE_MB = 10
MAX_IMAGE_WIDTH = 2048
MAX_IMAGE_HEIGHT = 2048
SUPPORTED_IMAGE_FORMATS = ["jpg", "jpeg", "png", "webp"]

DEFAULT_CURRENCY = "USD"
DEFAULT_LANGUAGE = "en"
