"""动画控制器"""
from enum import Enum


class PetState(Enum):
    IDLE = "idle"
    THINKING = "thinking"
    CELEBRATING = "celebrating"
    HUNGRY = "hungry"
    SLEEPING = "sleeping"
    TALKING = "talking"


# Animation configs: state -> (frame_count, fps)
ANIMATION_CONFIG = {
    PetState.IDLE: (3, 8),
    PetState.THINKING: (6, 6),
    PetState.CELEBRATING: (8, 10),
    PetState.HUNGRY: (4, 4),
    PetState.SLEEPING: (4, 3),
    PetState.TALKING: (4, 8),
}


class AnimationController:
    def __init__(self):
        self._state = PetState.IDLE
        self._frame = 0
        self._accumulator = 0.0  # accumulated delta time for frame advancement

    @property
    def state(self) -> PetState:
        return self._state

    @property
    def frame(self) -> int:
        return self._frame

    def set_state(self, state: PetState):
        if state != self._state:
            self._state = state
            self._frame = 0
            self._accumulator = 0.0

    def update(self, dt: float):
        """Update animation frame based on delta time"""
        config = ANIMATION_CONFIG.get(self._state, (3, 8))
        frame_count, fps = config
        interval = 1.0 / fps

        self._accumulator += dt
        while self._accumulator >= interval:
            self._accumulator -= interval
            self._frame = (self._frame + 1) % frame_count
