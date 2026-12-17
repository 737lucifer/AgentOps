from typing import Literal
from pydantic import BaseModel, Field ,model_validator


class IncidentClassification(BaseModel):

    service: str = Field(
        description="Name of the affected service"
    )

    category: Literal[
        "service_outage",
        "authentication",
        "database",
        "performance",
        "functional",
        "other"
    ] = Field(
        description="Category of the incident"
    )

    severity: Literal["P1", "P2", "P3", "P4"] = Field(
        description="Business severity of the incident"
    )

    summary: str = Field(
        description="Concise summary of the incident"
    )

    requires_investigation: bool = Field(
        description="Whether technical investigation is required"
    )

    business_impace:str = Field(description="Describe the customer or business impact")

    affected_scope:Literal["single_user", "multiple_users", "all_users", "unknown"] = Field(description="describes the affected scope")


    @model_validator(mode="after")
    def validate_pLevel(self):
        severity:str
        if self.severity == 'P1' or self.severity == 'P2' or self.severity == 'P3':
            if self.requires_investigation == False:
                raise ValueError("for this severity investigation is needed")
        else:
            if self.requires_investigation == True:
                raise ValueError("this severity dosent need investigation")
        return self