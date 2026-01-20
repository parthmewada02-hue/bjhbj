from typing import Any, Optional


class AppException(Exception):
    """Base exception class for the application"""
    def __init__(self, message: str, status_code: int = 500, details: Optional[Any] = None):
        self.message = message
        self.status_code = status_code
        self.details = details
        super().__init__(self.message)


class ValidationError(AppException):
    """Raised when validation fails"""
    def __init__(self, message: str = "Validation failed", details: Optional[Any] = None):
        super().__init__(message, status_code=422, details=details)


class NotFoundError(AppException):
    """Raised when a resource is not found"""
    def __init__(self, message: str = "Resource not found", details: Optional[Any] = None):
        super().__init__(message, status_code=404, details=details)


class ExternalAPIError(AppException):
    """Raised when an external API call fails"""
    def __init__(self, message: str = "External API error", details: Optional[Any] = None):
        super().__init__(message, status_code=502, details=details)


class DatabaseError(AppException):
    """Raised when a database operation fails"""
    def __init__(self, message: str = "Database operation failed", details: Optional[Any] = None):
        super().__init__(message, status_code=500, details=details)


class AuthenticationError(AppException):
    """Raised when authentication fails"""
    def __init__(self, message: str = "Authentication failed", details: Optional[Any] = None):
        super().__init__(message, status_code=401, details=details)


class AuthorizationError(AppException):
    """Raised when authorization fails"""
    def __init__(self, message: str = "Not authorized", details: Optional[Any] = None):
        super().__init__(message, status_code=403, details=details)


class ImageProcessingError(AppException):
    """Raised when image processing fails"""
    def __init__(self, message: str = "Image processing failed", details: Optional[Any] = None):
        super().__init__(message, status_code=500, details=details)


class AIGenerationError(AppException):
    """Raised when AI generation fails"""
    def __init__(self, message: str = "AI generation failed", details: Optional[Any] = None):
        super().__init__(message, status_code=500, details=details)
