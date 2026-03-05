import py_serializable

@py_serializable.serializable_class
class Bank:
  def __init__(self, *, Card: str, CardName: str, withdrawedAmount: str, withdrawedDate: str, withdrawedTime: str) -> None:
    self._Card = Card
    self._CardName = CardName
    self._withdrawedAmount = withdrawedAmount
    self._withdrawedDate = withdrawedDate
    self._withdrawedTime = withdrawedTime

  @property
  def Card(self) -> str:
    return self._Card
  
  @property
  def CardName(self) -> str:
    return self._CardName
  
  @property
  def withdrawedAmount(self) -> str:
    return self._withdrawedAmount
  
  @property
  def withdrawedDate(self) -> str:
    return self._withdrawedDate
  
  @property
  def withdrawedTime(self) -> str:
    return self._withdrawedTime