from random import randrange
from pathlib import Path


class common:
     def randomImage(folder=None):

          if folder == None:
               return

          x = list(folder.iterdir())
          result = x[randrange(len(x))]
          print(result)

          return result


assets_path = Path("ui/assets")