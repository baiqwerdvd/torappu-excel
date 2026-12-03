from ..common import BaseStruct


class PlayerOpenServerV3(BaseStruct):
    checkIn: "PlayerOpenServerV3.CheckIn"
    fullOpen: "PlayerOpenServerV3.FullOpen"
    mission: "PlayerOpenServerV3.Mission"

    class CheckIn(BaseStruct):
        groupId: str
        history: list[int]

    class FullOpen(BaseStruct):
        remain: int
        today: bool

    class Mission(BaseStruct):
        milestone: "PlayerOpenServerV3.Mission.Milestone"

        class Milestone(BaseStruct):
            groupId: str
            point: int
            got: list[int]
