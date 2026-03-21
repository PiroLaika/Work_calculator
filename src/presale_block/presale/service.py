from sqlalchemy.ext.asyncio import AsyncSession

from src.presale_block.presale.dao import PresaleDAO
from src.presale_block.preset.dao import PresetDAO
from src.presale_block.area.dao import AreaDAO
from src.presale_block.set.dao import SetDAO
from src.presale_block.set.schemas import SSetReturn
from src.presale_block.presale.schemas import (
    SPresaleAdd,
    SPresalePUT,
    SPresalePATCH,
    SPresaleBasicResponse,
    SPresaleFullResponse,
    SPresaleWithCaseSetAndRootAreaResponse,
    SPresaleWithRootAreaResponse,
)
from src.presale_block.area.schemas import (
    SAreaWithSetReturn,
    SAreaReturn,
    SAreaBasicReturn,
)


from src.exceptions import NotFoundException, ValidationException, BusinessException


class PresaleService:

    @classmethod
    async def get_basic_list(cls, session: AsyncSession) -> list[SPresaleBasicResponse]:
        """Получить базовый список расчетов"""
        presales = await PresaleDAO.find_all(session)

        return [
            SPresaleBasicResponse.model_validate(presale, from_attributes=True)
            for presale in presales
        ]

    @classmethod
    async def get_full_presale_by_id(
        cls, session: AsyncSession, id: int
    ) -> SPresaleFullResponse | None:

        # Получаем presale с root зоной
        presale_with_root_area = await PresaleDAO._get_presale_with_root_area(
            session, id
        )

        if not presale_with_root_area:
            return None

        # Собираем ID всех root areas
        root_areas_ids = [
            area.id for case in presale_with_root_area.cases for area in case.areas
        ]

        # Получаем всех потомков areas через path
        all_descendants = await AreaDAO._get_all_descendants_by_path(
            session, root_areas_ids
        )

        # Включаем также root areas в общий список
        all_areas = []
        for case in presale_with_root_area.cases:
            all_areas.extend(case.areas)
        all_areas.extend(all_descendants)

        # Собираем ID всех case
        case_ids = [case.id for case in presale_with_root_area.cases]

        # Собираем ID всех areas
        area_ids = [area.id for area in all_areas]

        # Получаем всех set, которые относятся к areas и cases
        all_sets = await SetDAO._get_all_set_by_area_ids_and_case_ids(
            session, area_ids, case_ids
        )

        # Добавлем set в area
        areas_with_sets = cls._insert_sets_in_areas(all_areas, all_sets)

        # Добавлем set в case
        presale_with_case_set_and_root_area = cls._insert_sets_in_cases(
            presale_with_root_area, all_sets
        )

        # Строим дерево
        area_tree = cls._build_tree(areas_with_sets)

        result_presale = cls._insert_area_tree_in_root_area(
            presale_with_case_set_and_root_area, area_tree
        )

        return SPresaleFullResponse.model_validate(result_presale, from_attributes=True)

    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> SPresaleBasicResponse:
        """Получить расчет по ID"""

        # Получаем расчет
        presale = await PresaleDAO.find_one_or_none_by_id(session, id)

        # Проверяем, что расчет найден
        if not presale:
            raise NotFoundException("Presale", id)

        return SPresaleBasicResponse.model_validate(presale, from_attributes=True)

    @classmethod
    async def create_presale(
        cls, session: AsyncSession, data: SPresaleAdd
    ) -> SPresaleBasicResponse:

        # Бизнес-проверки
        await cls._validate_foreign_keys(session, data.preset_id)

        # Проверка name
        await cls._validate_unique_name(session, data.name)

        # Создание расчета
        new_data = await PresaleDAO.add(session, **data.model_dump())

        if not new_data:
            raise BusinessException(
                message="Failed to create presale",
                details={"name": data.name},
            )

        return SPresaleBasicResponse.model_validate(new_data, from_attributes=True)

    @classmethod
    async def update_presale(
        cls, session: AsyncSession, data: SPresalePUT | SPresalePATCH
    ) -> SPresaleBasicResponse:
        """Обновить расчет"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Бизнес-проверки
        await cls._validate_foreign_keys(session, data.preset_id)

        # Проверка существования расчета
        existing = await PresaleDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Presale", data.id)

        # Валидация данных
        await cls._validate_unique_name(session, data.name, exclude_id=data.id)

        # Выполняем обновление
        try:
            updated = await PresaleDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating presale",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating presale",
                details={"operation": "update"},
            )

    @classmethod
    async def _validate_unique_name(
        cls, session: AsyncSession, name: str | None, exclude_id: int | None = None
    ) -> None:
        """Валидация данных расчета"""
        existing_name = None

        if name:
            existing_name = await PresaleDAO.find_one_or_none(session, name=name)

        if existing_name and (exclude_id is None or existing_name.id != exclude_id):
            raise ValidationException(
                message=f"Presale with name '{name}' already exists",
                errors={"name": "Already exists"},
            )

    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, preset_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка preset
        if preset_id:
            preset = await PresetDAO.find_one_or_none_by_id(session, preset_id)
            if not preset:
                raise NotFoundException("Preset", preset_id)

    @classmethod
    def _build_tree(cls, areas: list[SAreaWithSetReturn]) -> list[SAreaReturn]:
        if not areas:
            return []

        # Группируем по parent_id
        children_by_parent = {}
        for area in areas:
            if area.parent_id not in children_by_parent:
                children_by_parent[area.parent_id] = []
            children_by_parent[area.parent_id].append(area)

        # Находим корневые элементы (те, у которых parent_id is None или нет в словаре)
        root_areas = [area for area in areas if area.parent_id is None]

        # Строим дерево
        tree = []
        for root in root_areas:
            tree.append(cls._build_tree_with_dict(root, children_by_parent))

        return tree

    @classmethod
    def _build_tree(cls, areas: list[SAreaWithSetReturn]) -> list[SAreaReturn]:
        """Строит иерархическое дерево зон"""
        if not areas:
            return []
        
        # Группируем по parent_id
        children_by_parent = {}
        for area in areas:
            children_by_parent.setdefault(area.parent_id, []).append(area)
        
        # Находим корневые элементы
        root_areas = [area for area in areas if area.parent_id is None]
        
        # Строим дерево
        return [
            cls._build_tree_with_dict(root, children_by_parent)
            for root in root_areas
        ]

    @classmethod
    def _build_tree_with_dict(
        cls, 
        area: SAreaWithSetReturn, 
        children_by_parent: dict[int, list[SAreaWithSetReturn]]
    ) -> SAreaReturn:
        """Рекурсивно строит дерево зон"""
        area_dict = area.model_dump()
        
        # Рекурсивно добавляем детей
        children = children_by_parent.get(area.id, [])
        area_dict["children"] = [
            cls._build_tree_with_dict(child, children_by_parent)
            for child in children
        ]
        
        return SAreaReturn.model_validate(area_dict, from_attributes=True)

    @classmethod
    def _insert_sets_in_areas(
        cls, areas: list[SAreaBasicReturn], sets: list[SSetReturn]
    ) -> list[SAreaWithSetReturn]:
        """Вставляет сеты в зоны с использованием индекса"""
        if not areas:
            return []

        # Создаем индекс сетов по area_id
        sets_by_area = {}
        for set_obj in sets:
            if set_obj.area_id:
                sets_by_area.setdefault(set_obj.area_id, []).append(set_obj)

        # Строим результат
        result_areas = []
        for area in areas:
            area_dict = area.model_dump()
            area_dict["sets"] = sets_by_area.get(area_dict["id"], [])
            result_areas.append(
                SAreaWithSetReturn.model_validate(area_dict, from_attributes=True)
            )

        return result_areas

    @classmethod
    def _insert_sets_in_cases(
        cls, presale: SPresaleWithRootAreaResponse, sets: list[SSetReturn]
    ) -> SPresaleWithCaseSetAndRootAreaResponse:
        """Вставляет сеты в кейсы"""

        # Создаем индекс сетов по case_id
        sets_by_case = {}
        for set_obj in sets:
            if set_obj.case_id:
                sets_by_case.setdefault(set_obj.case_id, []).append(set_obj)

        # Обновляем пресейл
        presale_dict = presale.model_dump()
        for case in presale_dict["cases"]:
            case["sets"] = sets_by_case.get(case["id"], [])

        return SPresaleWithCaseSetAndRootAreaResponse.model_validate(
            presale_dict, from_attributes=True
        )

    @classmethod
    def _insert_area_tree_in_root_area(
        cls, 
        presale: SPresaleWithCaseSetAndRootAreaResponse, 
        area_tree: list[SAreaReturn]
    ) -> SPresaleFullResponse:
        """Вставляет дерево зон в кейсы"""
        
        # Создаем индекс зон по case_id
        areas_by_case = {}
        for area in area_tree:
            if area.case_id:
                areas_by_case.setdefault(area.case_id, []).append(area)
        
        # Обновляем пресейл
        presale_dict = presale.model_dump()
        for case in presale_dict["cases"]:
            case["areas"] = areas_by_case.get(case["id"], [])
        
        return SPresaleFullResponse.model_validate(presale_dict, from_attributes=True)
