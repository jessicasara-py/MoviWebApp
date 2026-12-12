from flask import Flask
from data_manager import DataManager

app = Flask(__name__)
data_manager = DataManager()

