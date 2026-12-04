from pydantic import BaseModel, ConfigDict, Field


class AssociationModel(BaseModel):
    """AssociationModel is a Pydantic model that represents information about an association."""

    model_config = ConfigDict(populate_by_name=True)

    id: str = Field(alias="id", description="Unique identifier of the association")
    id_ex: str | None = Field(
        default=None, alias="id_ex", description="External ID of the association"
    )
    siret: str | None = Field(
        default=None, alias="siret", description="SIRET number of the association"
    )
    rup_mi: str | None = Field(
        default=None, alias="rup_mi", description="RUP MI number of the association"
    )
    gestion: str | None = Field(
        default=None,
        alias="gestion",
        description="Gestion information of the association",
    )
    date_creation: str | None = Field(
        default=None, alias="data_creat", description="Creation date of the association"
    )
    date_declaration: str | None = Field(
        default=None,
        alias="date_declaration",
        description="Declaration date of the association",
    )
    date_publication: str | None = Field(
        default=None,
        alias="date_publi",
        description="Publication date of the association",
    )
    date_dissolution: str | None = Field(
        default=None,
        alias="date_disso",
        description="Dissolution date of the association",
    )
    nature: str | None = Field(
        default=None, alias="nature", description="Nature of the association"
    )
    groupement: str | None = Field(
        default=None, alias="groupement", description="Groupement of the association"
    )
    titre: str | None = Field(
        default=None, alias="titre", description="Title of the association"
    )
    titre_court: str | None = Field(
        default=None, alias="titre_court", description="Short title of the association"
    )
    objet: str | None = Field(
        default=None, alias="objet", description="Object of the association"
    )
    objet_social1: int | None = Field(
        default=None,
        alias="objet_social1",
        description="First social object of the association",
    )
    objet_social2: int | None = Field(
        default=None,
        alias="objet_social2",
        description="Second social object of the association",
    )
    adresse_complement: str | None = Field(
        default=None,
        alias="adrs_complement",
        description="Address complement of the association",
    )
    adresse_numero_voie: str | None = Field(
        default=None,
        alias="adrs_numvoie",
        description="Address street number of the association",
    )
    adresse_repetition: str | None = Field(
        default=None,
        alias="adrs_repetition",
        description="Address repetition of the association",
    )
    adresse_type_voie: str | None = Field(
        default=None,
        alias="adrs_typevoie",
        description="Address street type of the association",
    )
    adresse_libvoie: str | None = Field(
        default=None,
        alias="adrs_libvoie",
        description="Address street name of the association",
    )
    adresse_distribution: str | None = Field(
        default=None,
        alias="adrs_distrib",
        description="Address distribution of the association",
    )
    adresse_code_insee: str | None = Field(
        default=None,
        alias="adrs_codeinsee",
        description="Address INSEE code of the association",
    )
    adresse_code_postal: float | None = Field(
        default=None,
        alias="adrs_codepostal",
        description="Address postal code of the association",
    )
    adresse_lib_commune: str | None = Field(
        default=None,
        alias="adrs_libcommune",
        description="Address commune name of the association",
    )
    adrg_declarant: str | None = Field(
        default=None, alias="adrg_declarant", description="Declarant of the association"
    )
    adrg_complemid: str | None = Field(
        default=None,
        alias="adrg_complemid",
        description="Complementary ID of the association",
    )
    adrg_complemgeo: str | None = Field(
        default=None,
        alias="adrg_complemgeo",
        description="Geographical complement of the association",
    )
    adrg_libvoie: str | None = Field(
        default=None, alias="adrg_libvoie", description="Street name of the association"
    )
    adrg_distrib: str | None = Field(
        default=None,
        alias="adrg_distrib",
        description="Distribution of the association",
    )
    adrg_codepostal: str | None = Field(
        default=None,
        alias="adrg_codepostal",
        description="Postal code of the association",
    )
    adrg_achemine: str | None = Field(
        default=None,
        alias="adrg_achemine",
        description="Routing information of the association",
    )
    adrg_pays: str | None = Field(
        default=None, alias="adrg_pays", description="Country of the association"
    )
    dir_civilite: str = Field(
        default=None,
        alias="dir_civilite",
        description="Director civility of the association",
    )
    siteweb: str | None = Field(
        default=None, alias="siteweb", description="Website of the association"
    )
    publiweb: int | None = Field(
        default=None,
        alias="publiweb",
        description="Publication web status of the association",
    )
    observation: str | None = Field(
        default=None,
        alias="observation",
        description="Observations about the association",
    )
    position: str | None = Field(
        default=None, alias="position", description="Position of the association"
    )
    derniere_mise_a_jour: str | None = Field(
        default=None,
        alias="maj_time",
        description="Last update time of the association",
    )


class ResponseModel(BaseModel):
    total: int = Field(
        default=0, description="Total number of associations matching the query", ge=0
    )
    offset: int = Field(
        default=0, description="Offset of the current set of results", ge=0
    )
    results: list[AssociationModel] = Field(default_factory=list)
