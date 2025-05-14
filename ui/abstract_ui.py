from abc import ABC, abstractmethod
import pyray as pr
from baselogic.math import Vector2
from baselogic.objects import GameObject
from baselogic.colliders import Collider

class UI(ABC):
    """
    Абстрактный класс UI, который определяет базовый интерфейс для всех UI элементов.
    В отличие от GameObject, UI не зависит от расположения игрока и использует абсолютные координаты.
    """
    
    @abstractmethod
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик по UI элементу.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если элемент отреагировал на клик, False в противном случае.
        """
        pass
    
    @abstractmethod
    def draw(self, *args, **kwargs):
        """
        Отрисовывает UI элемент.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы, которые могут включать состояние элемента.
        """
        pass
        
    def to_game_object(self, z_index=0, name="ui_element", create_collider=True) -> GameObject:
        """
        Преобразует UI элемент в GameObject для добавления в GameObjectList.
        
        Args:
            z_index (int): Z-индекс для нового GameObject.
            name (str): Имя для нового GameObject.
            create_collider (bool): Создавать ли коллайдер для интерактивности.
            
        Returns:
            GameObject: Новый GameObject, соответствующий этому UI элементу.
        """
        # Предполагаем, что UI элементы имеют x, y, width, height
        if hasattr(self, 'x') and hasattr(self, 'y') and hasattr(self, 'width') and hasattr(self, 'height'):
            position = Vector2(self.x, self.y)
            size = Vector2(self.width, self.height)
            
            # Создаем коллайдер, если нужно
            collider = None
            if create_collider:
                collider = Collider(position, size, z_index)
                
            # Создаем GameObject
            # Выбор правильного класса GameObject в зависимости от типа UI элемента
            from baselogic.objects import GameObject, RectObject, ImageObject, TextObject
            
            # Для элементов с текстом создаем TextObject
            if hasattr(self, 'text') and hasattr(self, 'font_size'):
                # По умолчанию используем стандартный шрифт
                font_path = ""
                if hasattr(self, 'font_path'):
                    font_path = self.font_path
                    
                # Создаем TextObject для отображения текста
                obj = TextObject(
                    font_path=font_path,
                    name=name,
                    text=self.text,
                    font_size=self.font_size,
                    position=position,
                    size=size,
                    z_index=z_index,
                    collider=collider,
                    is_active=True,
                    color=self.text_color if hasattr(self, 'text_color') else (255, 255, 255, 255)
                )
                
                # Добавляем тег для идентификации UI элемента
                obj.add_tag("ui_element")
                
            # Для элементов с изображением создаем ImageObject
            elif hasattr(self, 'image_path') or hasattr(self, 'texture_path'):
                path = getattr(self, 'image_path', '') or getattr(self, 'texture_path', '')
                
                # Создаем ImageObject для отображения изображения
                obj = ImageObject(
                    path=path,
                    name=name,
                    position=position,
                    size=size,
                    z_index=z_index,
                    collider=collider,
                    is_active=True,
                    color=self.color if hasattr(self, 'color') else (255, 255, 255, 255)
                )
                
                # Добавляем тег для идентификации UI элемента
                obj.add_tag("ui_element")
                
            # По умолчанию создаем прямоугольный объект
            else:
                # Используем RectObject для простых прямоугольных элементов
                obj = RectObject(
                    name=name,
                    position=position,
                    size=size,
                    z_index=z_index,
                    collider=collider,
                    is_active=True,
                    color=self.background_color if hasattr(self, 'background_color') and self.background_color else (0, 0, 0, 0)
                )
                
                # Добавляем тег для идентификации UI элемента
                obj.add_tag("ui_element")
            
            # Сохраняем ссылку на UI элемент через словарь атрибутов
            # для избежания конфликтов с методами базового класса GameObject
            obj.__dict__['ui_element'] = self
            
            # Переопределяем методы для перенаправления вызовов на UI элемент
            original_update = obj.update
            
            def new_update(self):
                # Вызываем оригинальный метод update
                original_update()
                
                # Если у UI элемента есть метод update, вызываем его
                if hasattr(self.ui_element, 'update'):
                    # Получаем текущую позицию мыши
                    import pyray as pr
                    mouse_x = pr.get_mouse_x()
                    mouse_y = pr.get_mouse_y()
                    from baselogic.math import Vector2
                    mouse_pos = Vector2(mouse_x, mouse_y)
                    
                    # Обновляем UI элемент
                    self.ui_element.update(mouse_pos)
            
            # Заменяем метод update на новый
            obj.update = lambda: new_update(obj)
            
            # Связываем клик мыши с методом on_click UI элемента
            original_on_collision_enter = obj.on_collision_enter
            
            def new_on_collision_enter(self, gameobject):
                # Вызываем оригинальный метод, если есть
                original_on_collision_enter(gameobject)
                
                # Если это событие от мыши (должен быть специальный тег)
                if gameobject.check_tag("mouse"):
                    # Вызываем метод on_click UI элемента
                    if hasattr(self.ui_element, 'on_click'):
                        self.ui_element.on_click(gameobject.position)
            
            # Заменяем метод on_collision_enter на новый
            obj.on_collision_enter = lambda gameobject: new_on_collision_enter(obj, gameobject)
            
            return obj
        else:
            raise AttributeError("UI элемент должен иметь атрибуты x, y, width, height для преобразования в GameObject")

class UIContainer(UI):
    """
    Контейнер UI элементов, который позволяет группировать элементы и обрабатывать их как единый элемент.
    Реализует хранение элементов как в простом списке, так и в GameObjectList для оптимизации.
    """
    
    def __init__(self):
        """Инициализирует пустой список UI элементов и GameObjectList."""
        # Сохраняем обратную совместимость со старым кодом
        self.elements = []
        
        # Создаем GameObjectList для более эффективного управления
        from baselogic.scene import GameObjectList
        self.game_objects = GameObjectList()
        
        # Для определения размера контейнера, используем размеры экрана
        # или явно заданные размеры
        self.x = 0
        self.y = 0
        self.width = 800  # Будет переопределено, если есть screen_width
        self.height = 600  # Будет переопределено, если есть screen_height
    
    def add_element(self, element: UI):
        """
        Добавляет UI элемент в контейнер и в GameObjectList.
        
        Args:
            element (UI): UI элемент для добавления.
        """
        # Добавляем в обычный список для обратной совместимости
        self.elements.append(element)
        
        # Если элемент можно преобразовать в GameObject, то добавляем его в GameObjectList,
        # но с особым подходом для избежания рекурсивных deepcopy
        try:
            # Только для элементов, у которых есть необходимые атрибуты
            if hasattr(element, 'x') and hasattr(element, 'y') and hasattr(element, 'width') and hasattr(element, 'height'):
                # Создаем имя для GameObject на основе класса элемента
                element_name = f"{element.__class__.__name__}_{len(self.elements)}"
                
                # Создаем z_index в зависимости от порядка добавления
                z_index = len(self.elements) * 10
                
                try:
                    # Сначала пробуем с флагом do_copy=False, чтобы избежать рекурсии
                    game_obj = element.to_game_object(z_index=z_index, name=element_name)
                    self.game_objects.add(game_obj, do_copy=False)
                except Exception as e:
                    # Улучшенная обработка ошибок для любой проблемы, не только рекурсии
                    print(f"Ошибка при создании GameObject из UI элемента: {e}")
                    
                    # Создаем простой GameObject и связываем его с текущим UI-элементом
                    from baselogic.objects import GameObject
                    from baselogic.colliders import Collider
                    
                    position = Vector2(element.x, element.y)
                    size = Vector2(element.width, element.height)
                    
                    # Создаем базовый GameObject без сложных копирований
                    # Используем try-except для обработки возможных проблем с обновленным GameObject API
                    try:
                        game_obj = GameObject(
                            name=element_name,
                            position=position,
                            size=size,
                            z_index=z_index,
                            is_active=True
                        )
                    
                        # Добавляем простой коллайдер
                        game_obj.collider = Collider(
                            position=Vector2(0, 0),  # Относительные координаты
                            size=Vector2(1, 1),      # Относительный размер (1x1 = 100% объекта)
                            z_index=z_index,
                            gameobject=game_obj
                        )
                        
                        # Обновляем абсолютные координаты коллайдера в соответствии с объектом
                        if game_obj.collider:
                            game_obj.collider.update_absolute_position()
                            game_obj.collider.update_absolute_size()
                        
                        # Добавляем тег для идентификации
                        game_obj.add_tag("ui_element")
                        
                        # Сохраняем ссылку на UI элемент напрямую
                        game_obj.__dict__['ui_element'] = element
                        
                        # Безопасно добавляем в список
                        self.game_objects.add(game_obj, do_copy=False)
                        
                        print(f"Упрощенное добавление для {element_name}")
                    except Exception as e:
                        print(f"Ошибка при создании упрощенного GameObject: {e}")
                
        except Exception as e:
            # Если произошла ошибка, значит элемент нельзя преобразовать в GameObject
            # Это нормально для некоторых UI элементов без явных размеров
            print(f"Ошибка при добавлении элемента {element.__class__.__name__}: {e}")
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик для всех UI элементов в контейнере.
        Возвращает True, если хотя бы один элемент обработал клик.
        Использует оптимизацию через GameObjectList, если возможно.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если хотя бы один элемент отреагировал на клик, False в противном случае.
        """
        try:
            # Если есть элементы в GameObjectList, то сначала проверяем их
            # Это оптимизирует поиск кликнутого элемента, используя сортировку по z_index
            # Защищаем от возможных ошибок при работе с GameObjectList
            if hasattr(self, 'game_objects') and hasattr(self.game_objects, 'z_index_sorted'):
                for idx in reversed(self.game_objects.z_index_sorted):
                    try:
                        # Безопасно получаем объект с защитой от ошибок при обращении к несуществующим индексам
                        if not hasattr(self.game_objects, 'objects') or idx not in self.game_objects.objects:
                            continue
                        
                        obj = self.game_objects.objects[idx]
                        if obj is None:
                            continue
                            
                        if hasattr(obj, 'ui_element') and hasattr(obj, 'is_active') and obj.is_active:
                            # Проверяем, что ui_element существует и не None
                            if obj.ui_element is None:
                                continue
                                
                            # Создаем временный коллайдер для проверки клика
                            from baselogic.colliders import check_collision_force, Collider
                            in_bounds = False
                            
                            try:
                                if hasattr(obj, 'collider') and obj.collider:
                                    # Создаем одноточечный коллайдер для позиции курсора
                                    # Убедимся, что размер не 0, чтобы избежать проблем с обновленным colliders.py
                                    cursor_collider = Collider(
                                        position=pos,
                                        size=Vector2(1, 1),
                                        z_index=obj.collider.z_index  # Используем тот же z_index для совместимости
                                    )
                                    
                                    # Используем check_collision_force, который игнорирует проверку z_index
                                    in_bounds = check_collision_force(obj.collider, cursor_collider)
                                elif hasattr(obj, 'in_bound') and callable(obj.in_bound):
                                    # Запасной вариант, если у объекта есть метод in_bound
                                    in_bounds = obj.in_bound(pos)
                                else:
                                    # Проверяем вручную, если никакие другие методы недоступны
                                    if hasattr(obj, 'position') and hasattr(obj, 'size'):
                                        in_bounds = (pos.x >= obj.position.x and 
                                                    pos.x <= obj.position.x + obj.size.x and
                                                    pos.y >= obj.position.y and 
                                                    pos.y <= obj.position.y + obj.size.y)
                            except Exception as e:
                                print(f"Ошибка при проверке коллизии для {obj.name}: {e}")
                                continue
                            
                            # Проверяем, что у ui_element есть метод on_click
                            if in_bounds and hasattr(obj.ui_element, 'on_click') and callable(obj.ui_element.on_click):
                                try:
                                    if obj.ui_element.on_click(pos):
                                        return True
                                except Exception as e:
                                    print(f"Ошибка при вызове on_click для {obj.name}: {e}")
                    except Exception as e:
                        # В случае ошибки с одним объектом, продолжаем проверку других
                        print(f"Ошибка при проверке объекта GameObjectList с индексом {idx}: {e}")
                        continue
        except Exception as e:
            print(f"Ошибка при работе с GameObjectList: {e}")
        
        # Для объектов, которые не были добавлены в GameObjectList, 
        # проверяем их стандартным способом
        if hasattr(self, 'elements'):
            for element in self.elements:
                try:
                    if element is not None and hasattr(element, 'on_click') and callable(element.on_click):
                        try:
                            if element.on_click(pos):
                                return True
                        except Exception as e:
                            print(f"Ошибка при вызове on_click для элемента {element.__class__.__name__}: {e}")
                except Exception as e:
                    # В случае ошибки с одним элементом, продолжаем проверку других
                    print(f"Ошибка при проверке элемента: {e}")
                    continue
        
        return False
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает все UI элементы в контейнере.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        # Защищаем метод draw от возможных ошибок
        try:
            # Проверяем, есть ли список элементов
            if not hasattr(self, 'elements') or self.elements is None:
                return
                
            # Мы используем простой список для рисования, так как GameObjectList
            # используется в основном для оптимизации поиска и сортировки
            for element in self.elements:
                try:
                    if element is None:
                        continue
                        
                    if hasattr(element, 'draw') and callable(element.draw):
                        try:
                            element.draw(*args, **kwargs)
                        except Exception as e:
                            print(f"Ошибка при отрисовке элемента {element.__class__.__name__}: {e}")
                except Exception as e:
                    print(f"Ошибка при обработке элемента в методе draw: {e}")
                    continue
        except Exception as e:
            print(f"Критическая ошибка в методе draw контейнера: {e}")
