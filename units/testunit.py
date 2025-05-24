'''Тестовый юнит'''
from baselogic.objects import ImageObject
#from baselogic.scene import * <- пока не нужен
from baselogic.math import Vector2
#from units.action import AbstractAction <- пока не нужен
from units.units import AbstractUnit
#from units.inventory import * <- пока не нужен

class TestUnit(AbstractUnit, ImageObject):
    '''тестовый юнит'''
    def __init__(self, **kwargs):
        ImageObject.__init__(
            self,
            kwargs["minidrill1"], #path (тут чет надо бы с анимацией сделать, но я не придумал)
            kwargs[Vector2(0, 0)], #pos (ну... ээээээ)
            kwargs[Vector2(0, 0)], #scale (че за скейл? это я тупой или это size?)
            kwargs[1], #z_index (ну, еденичка наверн)
            kwargs[Vector2(0, 0)], #collider (я ни в чем не уверен...)
            kwargs[True], #is_active
            kwargs[(255, 255, 255, 255)], #color (только одно, а зачем?...)
        )
        self._hp = kwargs[10]
        self._name = kwargs["testunit"]

    def start(self):
        '''запуск'''
        ImageObject.start(self)
        #Наверно надо впиховать куда-нибудь сюда систему инвентаря?????????????????????????
        #я должен верить
        #я буду пытаться

    def update(self):
        '''обновление'''

    def end(self):
        '''завершение'''
        ImageObject.end()

    def change_hp(self, delta_hp):
        '''изменение hp

        Args:
            delta_hp (int): на сколько изменить hp
        '''
        self._hp += delta_hp

    def get_hp(self):
        '''получить hp'''
        return self._hp

#Значица проблема вот в чем, если я сейчас настакаю 70 таких классов,
#то потом когда мы будем решать ошибки в моем коде
#а как известно мой код это ересь, его придется редачить дольше чем писать с нуля

#у тебя флешбеки от 8 правок на пакмане?)))

#Я все еще не понял как работать с акшенами, к тому же нет ГРЕБАНОГО ShootingBehaviour
#КАК Я ДОЛЖЕН ПОДРУЖИТЬ ЮНИТА И ОРУЖИЕ???????
#КАК РАБОТЕТ НАША АРХИТЕКТУРА, Я НИЧЕГО НЕ ПОНИМАЮ, ЧЕСТНО. КАК ЭТО ВСЁ РАБОТАЕТ,
#Я ВООБЩЕ НЕ В КУРСЕ. ЭТА АРХИТЕКТУРА - ТЕМНЫЙ ЛЕС. КТО ЭТО ПРИДУМАЛ? Я В ЭТИХ КЛАССАХ И ФУНКЦИЯХ,
#КАК СВИНЬЯ В АПЕЛЬСИНАХ. ДАННЫЕ ЛЕТЯТ КУДА-ТО, А Я СИЖУ И ГЛЯЖУ, КАК БАРАН НА НОВЫЕ ВОРОТА.
#ЧТО ЭТО ЗА ФИГНЯ ТУТ ПРОИСХОДИТ? ПОЧЕМУ ОНО ТАК РАБОТАЕТ?
#Я УЖЕ ГОТОВ ВСЁ БРОСИТЬ И УЙТИ ПИТЬ ЧАЙ. РЕАЛЬНО ЗАДОЛБАЛО!

#Олег, успокойся
