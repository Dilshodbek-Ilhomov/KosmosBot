from aiogram.fsm.state import State, StatesGroup


class WeightState(StatesGroup):
    weight = State()
    world = State()


class AgeState(StatesGroup):
    age = State()
