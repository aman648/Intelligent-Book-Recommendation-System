import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import create_app
from app.ml.train import train_and_save
if __name__=="__main__":
    app=create_app()
    with app.app_context():
        print(train_and_save())
