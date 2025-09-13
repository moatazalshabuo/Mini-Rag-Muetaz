from helper.config import get_settig
import os
class BaseController:
    def __init__(self):
        self.settings = get_settig()
        self.convertSize = 1048576
        self.file_dir = os.path.dirname( os.path.dirname(__file__) )
    
        self.base_dir = os.path.join(self.file_dir,'assets/files')