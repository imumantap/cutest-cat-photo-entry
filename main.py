import os
import shutil

os.makedirs("/output", exist_ok=True)
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.jpg"), "/output/entry.png")
