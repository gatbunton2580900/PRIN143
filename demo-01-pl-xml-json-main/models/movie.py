import py_serializable

@py_serializable.serializable_class
class Movie:
  def __init__(self, *, Name: str, genre: str, rated: str, releasedDate: str, mainCast: str) -> None:
    self._Name = Name
    self._genre = genre
    self._rated = rated
    self._releasedDate = releasedDate
    self._mainCast = mainCast

  @property
  def Name(self) -> str:
    return self._Name
  
  @property
  def genre(self) -> str:
    return self._genre
  
  @property
  def rated(self) -> str:
    return self._rated
  
  @property
  def releasedDate(self) -> str:
    return self._releasedDate
  
  @property
  def mainCast(self) -> str:
    return self._mainCast