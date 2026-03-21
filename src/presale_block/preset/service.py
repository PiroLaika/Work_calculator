from sqlalchemy.ext.asyncio import AsyncSession

from src.presale_block.preset.dao import PresetDAO, PresetEquipmentDAO
from src.equipment_block.equipment.dao import EquipmentDAO
from src.equipment_block.type.dao import TypePropertyDAO
from src.presale_block.preset.schemas import (
    SPresetAdd,
    SPresetPUT,
    SPresetPATCH,
    SPresetBasicResponse,
    SPresetEquipmentAdd,
    SPresetEquipmentPUT,
    SPresetEquipmentPATCH,
    SPresetEquipmentBasicReturn
)
from src.exceptions import NotFoundException, ValidationException, BusinessException


class PresetService:

    @classmethod
    async def get_basic_list(cls, session: AsyncSession) -> list[SPresetBasicResponse]:
        """Получить базовый список preset"""
        presets = await PresetDAO.find_all(session)

        return [
            SPresetBasicResponse.model_validate(preset, from_attributes=True)
            for preset in presets
        ]

    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> SPresetBasicResponse:
        """Получить preset по ID"""

        # Получаем preset
        preset = await PresetDAO.find_one_or_none_by_id(session, id)

        # Проверяем, что preset найден
        if not preset:
            raise NotFoundException("Preset", id)

        return SPresetBasicResponse.model_validate(preset, from_attributes=True)

    @classmethod
    async def create_preset(
        cls, session: AsyncSession, data: SPresetAdd
    ) -> SPresetBasicResponse:

        # Проверка name
        await cls._validate_unique_name(session, data.name)

        # Создание preset
        new_data = await PresetDAO.add(session, **data.model_dump())

        if not new_data:
            raise BusinessException(
                message="Failed to create preset",
                details={"name": data.name},
            )

        return SPresetBasicResponse.model_validate(new_data, from_attributes=True)

    @classmethod
    async def update_preset(
        cls, session: AsyncSession, data: SPresetPUT | SPresetPATCH
    ) -> SPresetBasicResponse:
        """Обновить preset"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования preset
        existing = await PresetDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Preset", data.id)

        # Валидация данных
        await cls._validate_unique_name(session, data.name, exclude_id=data.id)

        # Выполняем обновление
        try:
            updated = await PresetDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating preset",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating preset",
                details={"operation": "update"},
            )

    @classmethod
    async def _validate_unique_name(
        cls, session: AsyncSession, name: str | None, exclude_id: int | None = None
    ) -> None:
        """Валидации данных preset"""
        existing_name = None

        if name:
            existing_name = await PresetDAO.find_one_or_none(session, name=name)

        if existing_name and (exclude_id is None or existing_name.id != exclude_id):
            raise ValidationException(
                message=f"Preset with name '{name}' already exists",
                errors={"name": "Already exists"},
            )
        

class PresetEquipmentService:

    @classmethod
    async def get_basic_list(cls, session: AsyncSession) -> list[SPresetEquipmentBasicReturn]:
        """Получить базовый список preset equipment"""
        presets = await PresetEquipmentDAO.find_all(session)

        return [
            SPresetEquipmentBasicReturn.model_validate(preset, from_attributes=True)
            for preset in presets
        ]

    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> SPresetEquipmentBasicReturn:
        """Получить preset equipment по ID"""

        # Получаем preset equipment
        data = await PresetEquipmentDAO.find_one_or_none_by_id(session, id)

        # Проверяем, что preset equipment найден
        if not data:
            raise NotFoundException("Preset equipment", id)

        return SPresetEquipmentBasicReturn.model_validate(data, from_attributes=True)

    @classmethod
    async def create_preset_equipment(
        cls, session: AsyncSession, data: SPresetEquipmentAdd
    ) -> SPresetEquipmentBasicReturn:

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.preset_id, data.type_property_id, data.equipment_id
        )

        # Создание preset equipment
        new_data = await PresetEquipmentDAO.add(session, **data.model_dump())

        if not new_data:
            raise BusinessException(
                message="Failed to create preset equipment",
                details={"preset id": data.preset_id},
            )

        return SPresetEquipmentBasicReturn.model_validate(new_data, from_attributes=True)

    @classmethod
    async def update_preset_equipment(
        cls, session: AsyncSession, data: SPresetEquipmentPUT | SPresetEquipmentPATCH
    ) -> SPresetEquipmentBasicReturn:
        """Обновить preset equipment"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.preset_id, data.type_property_id, data.equipment_id
        )

        # Проверка существования preset equipment
        existing = await PresetEquipmentDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Preset equipment", data.id)

        # Выполняем обновление
        try:
            updated = await PresetEquipmentDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating preset equipment",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating preset equipment",
                details={"operation": "update"},
            )
    
    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, preset_id: int | None, type_property_id: int | None, equipment_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка preset
        if preset_id:
            preset = await PresetDAO.find_one_or_none_by_id(session, preset_id)
            if not preset:
                raise NotFoundException("Preset", preset_id)

        # Проверка type_property
        if type_property_id:
            type_property = await TypePropertyDAO.find_one_or_none_by_id(session, type_property_id)
            if not type_property:
                raise NotFoundException("TypePropertys", type_property_id)

        # Проверка equipment
        if equipment_id:
            equipment = await EquipmentDAO.find_one_or_none_by_id(session, equipment_id)
            if not equipment:
                raise NotFoundException("Equipment", equipment_id)