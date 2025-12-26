"""
Vercel용 Flask 앱 엔트리포인트
"""
import sys
import os

# 상위 디렉토리를 Python 경로에 추가
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from web_app import app

# Vercel은 'app' 변수를 찾습니다
handler = app

