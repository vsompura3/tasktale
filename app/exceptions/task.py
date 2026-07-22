from app.exceptions.base import AppException


class CustomException(AppException):
    def __init__(self, status_code=404, message='Task not found'):
        super().__init__(status_code, message)
        self.status_code = status_code
        self.message = message
