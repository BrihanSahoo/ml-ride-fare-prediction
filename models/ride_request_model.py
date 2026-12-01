from pydantic import BaseModel,Field
class RideRequest(BaseModel):
    provider :str
    vehicle_type : str
    city:str
    
    distance_km: float = Field(gt=0)
    duration_min: float = Field(gt=0)
    
    hour: int = Field(ge=0, le=23)
    day_of_week: int = Field(ge=0, le=6)
    is_weekend: int = Field(ge=0, le=1)