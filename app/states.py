from aiogram.fsm.state import State, StatesGroup


class Register(StatesGroup):
    quiz1 = State()
    quiz2 = State()
    quiz3 = State()
    quiz4 = State()
    quiz5 = State()
    
    
class Newsletter(StatesGroup): # рассылка 
    message = State()

    

    