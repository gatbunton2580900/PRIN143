import py_serializable

@py_serializable.serializable_class
class Politician:
  def __init__(self, *, Name: str, position: str, birthDate: str, motto: str, ballotNumber: str) -> None:
    self._Name = Name
    self._position = position
    self._birthDate = birthDate
    self._motto = motto
    self._ballotNumber = ballotNumber

  @property
  def Name(self) -> str:
    return self._Name
  
  @property
  def position(self) -> str:
    return self._position
  
  @property
  def birthDate(self) -> str:
    return self._birthDate
  
  @property
  def motto(self) -> str:
    return self._motto
  
  @property
  def ballotNumber(self) -> str:
    return self._ballotNumber