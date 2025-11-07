"""
Netlify Function wrapper for FastAPI backend
"""
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../backend'))

from mangum import Mangum
from backend.app.main import app

# Create handler for Netlify Functions
handler = Mangum(app, lifespan="off")
