import requests
from bs4 import BeautifulSoup

class JudgeService:
    def __init__(self):
        self.supported_platforms = {
            'codeforces': self._handle_codeforces,
            'spoj': self._handle_spoj,
            'uva': self._handle_uva,
            'atcoder': self._handle_atcoder
        }
    
    def submit(self, platform, problem_id, code, language):
        handler = self.supported_platforms.get(platform.lower())
        if handler:
            return handler(problem_id, code, language)
        raise ValueError(f"不支持的平台: {platform}")

    def _get_language_id(self, platform, language):
        """获取各平台对应的语言ID"""
        lang_map = {
            'codeforces': {
                'python': '31',  # Python 3.8
                'cpp': '54'      # GNU G++17 7.3.0
            },
            'spoj': {
                'python': '116', # Python 3.9
                'cpp': '44'      # C++ (gcc 8.3)
            },
            'uva': {
                'python': '2',   # Python 3
                'cpp': '5'       # C++11
            },
            'atcoder': {
                'python': '4006',# Python (3.8.2)
                'cpp': '4004'    # C++ (GCC 9.2.1)
            }
        }
        return lang_map[platform].get(language, '1')  # 默认返回第一个语言选项

    def _handle_codeforces(self, problem_id, code, language):
        # Codeforces提交逻辑
        lang_id = self._get_language_id('codeforces', language)
        return {
            "status": "Submitted", 
            "platform": "Codeforces",
            "language_id": lang_id
        }

    def _handle_spoj(self, problem_id, code, language):
        # SPOJ提交逻辑
        lang_id = self._get_language_id('spoj', language)
        return {
            "status": "Submitted", 
            "platform": "SPOJ",
            "language_id": lang_id
        }

    def _handle_uva(self, problem_id, code, language):
        # UVa提交逻辑
        lang_id = self._get_language_id('uva', language)
        return {
            "status": "Submitted", 
            "platform": "UVa",
            "language_id": lang_id
        }

    def _handle_atcoder(self, problem_id, code, language):
        # AtCoder提交逻辑
        lang_id = self._get_language_id('atcoder', language)
        return {
            "status": "Submitted", 
            "platform": "AtCoder",
            "language_id": lang_id
        }
