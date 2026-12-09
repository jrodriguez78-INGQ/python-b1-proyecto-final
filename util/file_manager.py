import pandas as pd
# Gestiona la lectura y escritura 
class CSVFileManager:
  # Inicio la ruta
  def __init__(self,path: str):
    self.path = path
  # Lee los datos del archivo CSV  
  def read(self) -> str:
    return pd.read_csv(self.path)
  # Guarda los datos en un archivo CSV  
  def write(self,dataFrame):
    dataFrame.to_csv(self.path, index=False)
