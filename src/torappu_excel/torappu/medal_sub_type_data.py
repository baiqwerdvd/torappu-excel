from ..common import BaseStruct


class MedalSubTypeData(BaseStruct):
    medalSubType: str
    sortId: int
    medalSubTypeName: str
    medalParentType: str
    medalIds: list[str]
