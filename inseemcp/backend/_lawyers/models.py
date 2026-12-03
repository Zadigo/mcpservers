import pydantic


class FrenchLawyerModel(pydantic.BaseModel):
    """Represents a registered French lawyer and their associated law office.

    Validates and normalizes records from the French National Bar Council (CNB)
    directory. Supports both raw source column names (via validation aliases)
    and standardized English attribute names.
    """

    model_config = pydantic.ConfigDict(populate_by_name=True)

    salutation: str | None = pydantic.Field(
        default=None,
        validation_alias="civilit",
        description="Title or salutation (e.g., Maître, M., Mme)",
    )
    is_employed: bool = pydantic.Field(
        default=False,
        validation_alias="acSalarie",
        description="Whether the lawyer practices as a salaried employee",
    )
    bar_association: str | None = pydantic.Field(
        default=None,
        validation_alias="Barreau",
        description="Name of the bar association",
    )
    bar_association_id: str | None = pydantic.Field(
        default=None,
        validation_alias="BarreauId",
        description="Unique identifier of the bar association",
    )
    lawyer_cnbf_code: str | None = pydantic.Field(
        default=None,
        validation_alias="avCnbfCode",
        description="CNBF (French National Bar Pension Fund) code",
    )
    spoken_language: str | None = pydantic.Field(
        default=None,
        validation_alias="avLANG",
        description="Languages spoken by the lawyer",
    )
    last_name: str | None = pydantic.Field(
        default=None,
        validation_alias="avNom",
        description="Lawyer's last name",
    )
    first_name: str | None = pydantic.Field(
        default=None,
        validation_alias="avPrenom",
        description="Lawyer's first name",
    )
    bar_admission_date: str | None = pydantic.Field(
        default=None,
        validation_alias="avBarEntree",
        description="Date of admission to the current bar association",
    )
    office_address_line_1: str | None = pydantic.Field(
        default=None,
        validation_alias="cbAdresse1",
        description="Primary street address of the law office",
    )
    office_address_line_2: str | None = pydantic.Field(
        default=None,
        validation_alias="cbAdresse2",
        description="Secondary address line of the law office",
    )
    office_postal_code: str | None = pydantic.Field(
        default=None,
        validation_alias="cbCp",
        description="Postal code of the law office",
    )
    office_city: str | None = pydantic.Field(
        default=None,
        validation_alias="cbVille",
        description="City of the law office",
    )
    office_phone: str | None = pydantic.Field(
        default=None,
        validation_alias="cbTel",
        description="Phone number of the law office",
    )
    office_fax: str | None = pydantic.Field(
        default=None,
        validation_alias="cbFax",
        description="Fax number of the law office",
    )
    office_siren: str | None = pydantic.Field(
        default=None,
        validation_alias="cbSiretSiren",
        description="SIREN registration number of the law office",
    )
    office_nic: str | None = pydantic.Field(
        default=None,
        validation_alias="cbSiretNic",
        description="NIC (Internal Classification Number) component of the SIRET",
    )
    office_company_name: str | None = pydantic.Field(
        default=None,
        validation_alias="cbRaisonSociale",
        description="Registered business name of the law office",
    )
    activity_start_date: str | None = pydantic.Field(
        default=None,
        validation_alias="acDateEntree",
        description="Start date of current activity or practice",
    )
    office_legal_form: str | None = pydantic.Field(
        default=None,
        validation_alias="cbFormJuri",
        description="Legal structure of the law office (e.g., SELARL, SCP, EI)",
    )
    professional_email: str | None = pydantic.Field(
        default=None,
        validation_alias="avMelOrdre",
        description="Official bar association email address",
    )
    specialty_1: str | None = pydantic.Field(
        default=None,
        validation_alias="spLibelle1",
        description="Primary legal specialization",
    )
    specialty_2: str | None = pydantic.Field(
        default=None,
        validation_alias="spLibelle2",
        description="Secondary legal specialization",
    )
    specialty_3: str | None = pydantic.Field(
        default=None,
        validation_alias="spLibelle3",
        description="Tertiary legal specialization",
    )
    oath_date: str | None = pydantic.Field(
        default=None,
        validation_alias="acDateSerment",
        description="Date the lawyer took the bar oath",
    )
    practice_start_date: str | None = pydantic.Field(
        default=None,
        validation_alias="avDateExer",
        description="Year or date the lawyer began practicing",
    )
    registration_status: float | None = pydantic.Field(
        default=None,
        validation_alias="avInscription",
        description="Bar registration status or code",
    )
