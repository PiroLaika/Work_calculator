from src.dao.base import BaseDAO
from src.presale_block.cases.models import Case

from src.presale_block.presales.schemas import SPreSaleWithRootAreaResponse, SPreSaleWithCaseSetAndRootAreaResponse
from src.presale_block.sets.schemas import SSetBasicReturn

class CasesDAO(BaseDAO):
    model = Case



    @classmethod
    def _insert_sets_in_cases(cls, presale: SPreSaleWithRootAreaResponse, sets: list[SSetBasicReturn]) -> SPreSaleWithCaseSetAndRootAreaResponse | None:

        presale_dict = presale.model_dump()    

        for case in presale_dict['cases']:
            case['sets'] = []
            for set in sets:            
                if set.case_id and set.case_id == case['id']:
                    case['sets'].append(set)
        
        # Приобразуем presale_dict в Pydantic модель
        presale_validate = SPreSaleWithCaseSetAndRootAreaResponse.model_validate(presale_dict, from_attributes=True)

        return presale_validate