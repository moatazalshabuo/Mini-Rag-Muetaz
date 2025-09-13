from enum import Enum

class ResponseSignal(Enum):

    FILE_VALIDATION_SUCCESS = 'file_validate_successfully'
    FILE_TYPE_NOT_SUPPORTED = 'file_type_not_supported'
    FILE_SIZE_EXCEEDED = 'file_upload_success'
    FILE_UPLOAD_SUCCESS = 'file_upload_success'
    FILE_UPLOAD_FAIELD = 'file_upload_failed'

    