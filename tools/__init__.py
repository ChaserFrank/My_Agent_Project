"""
Advanced Assistant Agent Tools
Collection of tools and utilities for the agent
"""

from .web_search import search_web, search_web_advanced
from .calculator import calculate, convert_units, solve_equation
from .weather import get_weather, get_weather_forecast, get_weather_alerts, get_air_quality
from .file_processor import process_file
from .task_manager import manage_tasks
from .code_helper import assist_with_code, get_code_snippets

__all__ = [
    'search_web',
    'search_web_advanced',
    'calculate',
    'convert_units',
    'solve_equation',
    'get_weather',
    'get_weather_forecast',
    'get_weather_alerts',
    'get_air_quality',
    'process_file',
    'manage_tasks',
    'assist_with_code',
    'get_code_snippets'
]

__version__ = '1.0.0'