import asyncio
import os
import ssl
from typing import Any, Dict, List

import certifi
from dotenv import load_dotenv

from langchain_text_splitter import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_pinecone import Pinecone
from langchain_tavily import TavilyCrawl, TavilyExtract, TavilyMap

from logging import Colors, log_error, log_info, log_success, log_warning, log_header

load_dotenv()

