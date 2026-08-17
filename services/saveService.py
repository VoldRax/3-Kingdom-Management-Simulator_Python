import pickle 


class SaveService:

    def __init__(self, kingdom):
        self.kingdom = kingdom

    def save(self):
        try: 
            with open(f"sav.dat", "wb") as gameSave:
                pickle.dump(self.kingdom, gameSave)
        except Exception as e:
            print(e)
         

    def load(self):
        try: 
            with open(f"sav.dat", "rb") as gameSave:
                savedGameState = pickle.load(gameSave)
                self.kingdom = savedGameState
        except Exception as e:
                print(e)

    def autosave(self):
        pass