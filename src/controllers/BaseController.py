from helpers.config import get_setting
import os
import random
import string
class BaseController:
    def __init__(self):
        self.app_setting = get_setting()
        self.base_dir = os.path.dirname( os.path.dirname(__file__) )
        self.files_dir = os.path.join(self.base_dir,f'assets/files')

    def genrate_random_string(self,len_str:int=12):
        return ''.join(random.choices(string.ascii_lowercase+ string.digits,k=len_str))