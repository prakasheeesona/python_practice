class DataBaseConnection:
    def connect(Self):
        print("connected to database")

class DataPipeline:
    def __init__(self):
        self.database=DataBaseConnection()

    def run(self):
        self.database.connect()
        print("building pipeline")

pipeline1=DataPipeline()
pipeline1.run()