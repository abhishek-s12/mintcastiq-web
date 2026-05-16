print("LOADING MODELS INIT")
print("DimSet imported?", "DimSet" in globals())

# -----------------------------
# Import Managers
# -----------------------------
from .managers.active_manager import ActiveManager

# -----------------------------
# Import Base classes
# -----------------------------
from .soft_delete_mixin import SoftDeleteMixin
from .base_identity import BaseIdentity

# ----------------------------- 
# Import Dimension Models   
# -----------------------------
from .dim_set import DimSet
from .dim_card import DimCard   
from .dim_grade import DimGrade  
from .dim_users import DimUsers    
from .fact_sessions import FactSessions

# ----------------------------- 
# Import Fact Models    
# -----------------------------
from .fact_card_events import FactCardEvents   
from .fact_inventory import FactInventory
from .fact_inventory_detail import FactInventoryDetail
from .fact_player_master import FactPlayerMaster
from .fact_team_master import FactTeamMaster
from .fact_users_otp import FactUsersOTP
from .fact_card_validation import FactCardValidation

# -----------------------------
# Import Helper Models
# -----------------------------
from .bridge_player_team import BridgePlayerTeam

# -----------------------------
# Import Checklist Ingest Models
# -----------------------------
from .checklist_upload import ChecklistUpload
from .staging.stg_card import StgCard


#------------------------------
# Import Reference Models
#------------------------------
from .ref_team import RefTeam
from .ref_team_alias import RefTeamAlias

#------------------------------
# Import enums
#------------------------------
from .enums import SportEnum, LeagueEnum

__all__ = [
    "DimSet", "DimCard", "DimGrade", "DimUsers", "FactSessions",
    "FactCardEvents", "FactInventory", "FactInventoryDetail",
    "FactPlayerMaster", "FactTeamMaster", "FactUsersOTP",
    "BridgePlayerTeam", "ChecklistUpload",
    "BaseIdentity", "SoftDeleteMixin", "ActiveManager",
    "RefTeam", "RefTeamAlias", "StgCard", "SportEnum", "LeagueEnum"
]
