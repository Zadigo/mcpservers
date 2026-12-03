from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class Pagination(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    total: int = Field(0, alias="total", description="Total items")
    nombre: int = Field(0, alias="nombre", description="Number of items")
    curseur_suivant: str = Field("", alias="curseurSuivant", description="Next cursor")


class SingleItem(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    item: UniteLegale = Field(..., alias="item", description="The legal unit")
    score: float = Field(..., alias="score", description="Relevance score")


class MultipleItemsResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    pagination: Pagination = Field(
        ..., alias="pagination", description="Pagination info"
    )
    items: list[SingleItem] = Field(
        default_factory=list, alias="items", description="List of items"
    )


class UniteLegale(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    siren: str | None = Field(
        None,
        alias="siren",
        description="Siren number: a 9-digit unique identifier assigned by INSEE to every legal unit registered in the Sirene directory. Once assigned, it cannot be reused.",
    )
    statut_diffusion_unite_legale: str | None = Field(
        None,
        alias="statutDiffusionUniteLegale",
        description="Diffusion status of the legal unit. 'O' indicates the legal unit is part of the public diffusion (accessible to the general public).",
    )
    unite_purgee_unite_legale: bool | None = Field(
        None,
        alias="unitePurgeeUniteLegale",
        description="Indicates whether the legal unit is a purged unit (true if purged). For non-purged units, this variable is not present in the response.",
    )
    date_creation_unite_legale: date | None = Field(
        None,
        alias="dateCreationUniteLegale",
        description="Date of creation of the legal unit.",
    )
    etat_unite_legale: str | None = Field(
        None,
        alias="etatUniteLegale",
        description="Administrative state of the legal unit during the period. A = active enterprise, C = ceased enterprise.",
    )
    date_effet_etat_unite_legale: date | None = Field(
        None,
        alias="dateEffetEtatUniteLegale",
        description="Effective date of the administrative state of the legal unit.",
    )
    date_naissance_unite_legale: str | None = Field(
        None,
        alias="dateNaissanceUniteLegale",
        description="Birth date of the natural person (legal unit). Expected format: YYYYMMDD (AAAAMMJJ in French). Null for legal entities (personnes morales).",
    )
    code_commune_naissance_unite_legale: str | None = Field(
        None,
        alias="codeCommuneNaissanceUniteLegale",
        description="INSEE code of the commune of birth for the natural person. Null for legal entities.",
    )
    code_pays_naissance_unite_legale: str | None = Field(
        None,
        alias="codePaysNaissanceUniteLegale",
        description="Code of the country of birth for the natural person. Null for legal entities.",
    )
    libelle_nationalite_unite_legale: str | None = Field(
        None,
        alias="libelleNationaliteUniteLegale",
        description="Nationality label of the natural person. Null for legal entities.",
    )
    sigle_unite_legale: str | None = Field(
        None,
        alias="sigleUniteLegale",
        description="Acronym or abbreviated form of the corporate name or denomination of the legal entity. Null for natural persons (personnes physiques).",
    )
    sexe_unite_legale: str | None = Field(
        None,
        alias="sexeUniteLegale",
        description="Gender of the natural person: M (male) or F (female). Null for legal entities.",
    )
    prenom1_unite_legale: str | None = Field(
        None,
        alias="prenom1UniteLegale",
        description="First declared first name of the natural person. Null for legal entities.",
    )
    prenom2_unite_legale: str | None = Field(
        None,
        alias="prenom2UniteLegale",
        description="Second declared first name of the natural person. Null for legal entities.",
    )
    prenom3_unite_legale: str | None = Field(
        None,
        alias="prenom3UniteLegale",
        description="Third declared first name of the natural person. Null for legal entities.",
    )
    prenom4_unite_legale: str | None = Field(
        None,
        alias="prenom4UniteLegale",
        description="Fourth declared first name of the natural person. Null for legal entities.",
    )
    pseudonyme_unite_legale: str | None = Field(
        None,
        alias="pseudonymeUniteLegale",
        description="Pseudonym used by the natural person in the exercise of their activity, generally literary or artistic. Null for legal entities.",
    )
    nom_unite_legale: str | None = Field(
        None,
        alias="nomUniteLegale",
        description="Birth name (family name) of the natural person. Null for legal entities.",
    )
    nom_usage_unite_legale: str | None = Field(
        None,
        alias="nomUsageUniteLegale",
        description="Usage name of the natural person, if different from the birth name. Null for legal entities.",
    )
    denomination_unite_legale: str | None = Field(
        None,
        alias="denominationUniteLegale",
        description="Corporate name (raison sociale) or denomination of the legal entity. This is the name under which the legal entity is declared. Null for natural persons.",
    )
    categorie_juridique_unite_legale: str | None = Field(
        None,
        alias="categorieJuridiqueUniteLegale",
        description="Legal category of the legal unit, coded according to the INSEE legal categories nomenclature (over 300 categories, 4-digit codes). Value is '1000' for natural persons.",
    )
    activite_principale_unite_legale: str | None = Field(
        None,
        alias="activitePrincipaleUniteLegale",
        description="Principal activity (APE code) of the legal unit during the period. A 4-digit code plus 1 letter, extracted from the French NAF (Nomenclature d'Activités Française).",
    )
    nomenclature_activite_principale_unite_legale: str | None = Field(
        None,
        alias="nomenclatureActivitePrincipaleUniteLegale",
        description="Nomenclature used to code the principal activity. Indicates which activity nomenclature (e.g., NAFRev2, NAF25) the activitePrincipaleUniteLegale variable is based on.",
    )
    date_effet_activite_principale_unite_legale: date | None = Field(
        None,
        alias="dateEffetActivitePrincipaleUniteLegale",
        description="Effective date of the principal activity for the legal unit.",
    )
    activite_principale_naf08_unite_legale: str | None = Field(
        None,
        alias="activitePrincipaleNAF08UniteLegale",
        description="Principal activity of the legal unit coded specifically according to the NAF 2008 (NAF rév. 2) nomenclature.",
    )
    date_effet_naf08_unite_legale: date | None = Field(
        None,
        alias="dateEffetNAF08UniteLegale",
        description="Effective date of the NAF 2008 activity coding for the legal unit.",
    )
    nic_siege_unite_legale: str | None = Field(
        None,
        alias="nicSiegeUniteLegale",
        description="NIC (Numéro Interne de Classement) of the head office for the period. The Siret of the head office is obtained by concatenating the Siren number and this NIC.",
    )
    identifiant_association_unite_legale: str | None = Field(
        None,
        alias="identifiantAssociationUniteLegale",
        description="Registration number in the National Directory of Associations (RNA) or other association directory.",
    )
    economie_sociale_solidaire_unite_legale: str | None = Field(
        None,
        alias="economieSocialeSolidaireUniteLegale",
        description="Indicates whether the legal unit belongs to the Social and Solidarity Economy (ESS) sector. Values: O (yes), N (no), or null.",
    )
    societe_mission_unite_legale: str | None = Field(
        None,
        alias="societeMissionUniteLegale",
        description="Indicates whether the legal unit holds the 'Société à Mission' status (mission-driven company).",
    )
    date_dernier_traitement_unite_legale: datetime | None = Field(
        None,
        alias="dateDernierTraitementUniteLegale",
        description="Date of the last update made to the Sirene directory for this Siren number. Format: YYYY-MM-DDTHH:MM:SS.",
    )


# #####
# Establihsments
# #####


class PeriodeDate(BaseModel):
    """Represents a date range (debut/fin) for historized fields."""

    model_config = ConfigDict(populate_by_name=True)

    debut: date | None = Field(
        None, alias="debut", description="Start date of the period."
    )
    fin: date | None = Field(None, alias="fin", description="End date of the period.")


class PeriodeDateTime(BaseModel):
    """Represents a datetime range (debut/fin) for the last processing date."""

    model_config = ConfigDict(populate_by_name=True)

    debut: datetime | None = Field(
        None, alias="debut", description="Start timestamp of the period."
    )
    fin: datetime | None = Field(
        None, alias="fin", description="End timestamp of the period."
    )


class Etablissement(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    siren: list[str] | None = Field(
        None,
        alias="siren",
        description="Siren number of the legal unit (entreprise) to which the establishment belongs. A 9-digit identifier.",
    )
    nic: list[str] | None = Field(
        None,
        alias="nic",
        description="NIC of the establishment. A 5-digit identifier.",
    )
    siret: list[str] | None = Field(
        None,
        alias="siret",
        description="Siret number of the establishment. A 14-digit identifier formed by concatenating the Siren (9 digits) and the NIC (5 digits).",
    )
    activite_principale_etablissement: list[str] | None = Field(
        None,
        alias="activitePrincipaleEtablissement",
        description="Principal activity (APE code) of the establishment. A code of 4 digits plus 1 letter, extracted from the French NAF (Nomenclature d'Activités Française).",
    )
    etat_etablissement: list[str] | None = Field(
        None,
        alias="etatEtablissement",
        description="Administrative state of the establishment. Typically 'A' (active) or 'C' (ceased).",
    )
    statut_diffusion_etablissement: list[str] | None = Field(
        None,
        alias="statutDiffusionEtablissement",
        description="Diffusion status of the establishment. 'O' indicates the establishment is publicly diffusable.",
    )
    date_creation_etablissement: PeriodeDate | None = Field(
        None,
        alias="dateCreationEtablissement",
        description="Date of creation of the establishment, provided as a period (debut/fin).",
    )
    appellations_etablissement: list[str] | None = Field(
        None,
        alias="appellationsEtablissement",
        description="Trade names or appellations associated with the establishment.",
    )
    complement_adresse_etablissement: list[str] | None = Field(
        None,
        alias="complementAdresseEtablissement",
        description="Additional address information for the establishment (e.g., building, floor, or distribution speciale).",
    )
    numero_voie_etablissement: list[str] | None = Field(
        None,
        alias="numeroVoieEtablissement",
        description="Street number of the establishment's address. If multiple numbers are indicated (e.g., 5-7), the first number is recorded here.",
    )
    indice_repetition_etablissement: list[str] | None = Field(
        None,
        alias="indiceRepetitionEtablissement",
        description="Repetition index in the street for the establishment's address (e.g., BIS, TER). Optional and associated with the street number.",
    )
    numero_voie_fin_etablissement: list[str] | None = Field(
        None,
        alias="numeroVoieFinEtablissement",
        description="End street number for the establishment's address, used when an address spans a range of numbers.",
    )
    type_voie_etablissement: list[str] | None = Field(
        None,
        alias="typeVoieEtablissement",
        description="Type of street (e.g., RUE, AVENUE, BOULEVARD) for the establishment's address.",
    )
    libelle_voie_etablissement: list[str] | None = Field(
        None,
        alias="libelleVoieEtablissement",
        description="Label (name) of the street for the establishment's address.",
    )
    libelle_commune_etablissement: list[str] | None = Field(
        None,
        alias="libelleCommuneEtablissement",
        description="Label of the commune (municipality) for the establishment's address.",
    )
    libelle_pays_etranger_etablissement: list[str] | None = Field(
        None,
        alias="libellePaysEtrangerEtablissement",
        description="Label of the foreign country for the establishment's address, if located outside France.",
    )
    code_officiel_geographique_etablissement: list[str] | None = Field(
        None,
        alias="codeOfficielGeographiqueEtablissement",
        description="Official geographic code (COG) of the commune for the establishment's address, as defined by INSEE.",
    )
    code_postal_etablissement: str | None = Field(
        None,
        alias="codePostalEtablissement",
        description="Postal code of the establishment's address.",
    )
    etablissement_siege: bool | None = Field(
        None,
        alias="etablissementSiege",
        description="Indicator specifying whether the Siret is that of the head office (siège) or not.",
    )
    date_dernier_traitement_etablissement: PeriodeDateTime | None = Field(
        None,
        alias="dateDernierTraitementEtablissement",
        description="Date of the last update made to the Sirene directory for this establishment, provided as a period (debut/fin). Format: YYYY-MM-DDTHH:MM:SS.",
    )
    champs: list[str] | None = Field(
        None,
        alias="champs",
        description="List of fields requested in the response. Used as a parameter to restrict the variables returned by the API.",
    )
    nombre: int | None = Field(
        None,
        alias="nombre",
        description="Number of results to display per page. Default value is 20 for JSON responses.",
    )
    curseur: str | None = Field(
        None,
        alias="curseur",
        description="Pagination cursor used to retrieve the next page of results. Recommended for deep pagination in JSON format.",
    )
    afficher_score: bool | None = Field(
        None,
        alias="afficherScore",
        description="Indicator for whether to display the relevance score in the response.",
    )
