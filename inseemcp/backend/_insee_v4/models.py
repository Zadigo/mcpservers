from pydantic import BaseModel, ConfigDict, Field


class Pagination(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    total: int = Field(0, alias="total", description="Total items")
    nombre: int = Field(0, alias="nombre", description="Number of items")
    curseur_suivant: str = Field("", alias="curseurSuivant", description="Next cursor")


class SingleItem[T](BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    item: T = Field(..., alias="item", description="The legal unit")
    score: float | None = Field(
        default=None, alias="score", description="Relevance score"
    )


class MultipleItemsResponse[T](BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    pagination: Pagination = Field(
        ..., alias="pagination", description="Pagination info"
    )
    items: list[SingleItem[T]] = Field(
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
    # date_creation_unite_legale: date | None = Field(
    #     None,
    #     alias="dateCreationUniteLegale",
    #     description="Date of creation of the legal unit.",
    # )
    date_creation_unite_legale: str | None = Field(
        None,
        alias="dateCreationUniteLegale",
        description="Date of creation of the legal unit.",
    )
    etat_unite_legale: str | None = Field(
        None,
        alias="etatUniteLegale",
        description="Administrative state of the legal unit during the period. A = active enterprise, C = ceased enterprise.",
    )
    # date_effet_etat_unite_legale: date | None = Field(
    #     None,
    #     alias="dateEffetEtatUniteLegale",
    #     description="Effective date of the administrative state of the legal unit.",
    # )
    date_effet_etat_unite_legale: str | None = Field(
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
    # date_effet_activite_principale_unite_legale: date | None = Field(
    #     None,
    #     alias="dateEffetActivitePrincipaleUniteLegale",
    #     description="Effective date of the principal activity for the legal unit.",
    # )
    date_effet_activite_principale_unite_legale: str | None = Field(
        None,
        alias="dateEffetActivitePrincipaleUniteLegale",
        description="Effective date of the principal activity for the legal unit.",
    )
    activite_principale_naf08_unite_legale: str | None = Field(
        None,
        alias="activitePrincipaleNAF08UniteLegale",
        description="Principal activity of the legal unit coded specifically according to the NAF 2008 (NAF rév. 2) nomenclature.",
    )
    # date_effet_naf08_unite_legale: date | None = Field(
    #     None,
    #     alias="dateEffetNAF08UniteLegale",
    #     description="Effective date of the NAF 2008 activity coding for the legal unit.",
    # )
    date_effet_naf08_unite_legale: str | None = Field(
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
    # date_dernier_traitement_unite_legale: datetime | None = Field(
    #     None,
    #     alias="dateDernierTraitementUniteLegale",
    #     description="Date of the last update made to the Sirene directory for this Siren number. Format: YYYY-MM-DDTHH:MM:SS.",
    # )
    date_dernier_traitement_unite_legale: str | None = Field(
        None,
        alias="dateDernierTraitementUniteLegale",
        description="Date of the last update made to the Sirene directory for this Siren number. Format: YYYY-MM-DDTHH:MM:SS.",
    )


# #####
# Establishments
# #####


class AdresseEtablissement(BaseModel):
    complement_adresse_etablissement: str | None = Field(
        None,
        alias="complementAdresseEtablissement",
        description="Additional address information for the establishment (building, floor, apartment, etc.).",
    )
    numero_voie_etablissement: str | None = Field(
        None,
        alias="numeroVoieEtablissement",
        description="Street number of the establishment's address.",
    )
    indice_repetition_etablissement: str | None = Field(
        None,
        alias="indiceRepetitionEtablissement",
        description="Repetition index in the street for the establishment's address (e.g., BIS, TER).",
    )
    numero_voie_fin_etablissement: str | None = Field(
        None,
        alias="numeroVoieFinEtablissement",
        description="End street number for the establishment's address, used when the address spans a range of numbers.",
    )
    indice_repetition_fin_etablissement: str | None = Field(
        None,
        alias="indiceRepetitionFinEtablissement",
        description="End repetition index in the street for the establishment's address.",
    )
    type_voie_etablissement: str | None = Field(
        None,
        alias="typeVoieEtablissement",
        description="Type of street (e.g., RUE, AVENUE, BOULEVARD) for the establishment's address.",
    )
    libelle_voie_etablissement: str | None = Field(
        None,
        alias="libelleVoieEtablissement",
        description="Label (name) of the street for the establishment's address.",
    )
    code_postal_etablissement: str | None = Field(
        None,
        alias="codePostalEtablissement",
        description="Postal code of the establishment's address.",
    )
    libelle_commune_etablissement: str | None = Field(
        None,
        alias="libelleCommuneEtablissement",
        description="Label of the commune (municipality) for the establishment's address in France.",
    )
    libelle_commune_etranger_etablissement: str | None = Field(
        None,
        alias="libelleCommuneEtrangerEtablissement",
        description="Label of the foreign commune/locality for an address located outside France.",
    )
    code_commune_etablissement: str | None = Field(
        None,
        alias="codeCommuneEtablissement",
        description="INSEE code of the commune for the establishment's address.",
    )
    code_pays_etranger_etablissement: str | None = Field(
        None,
        alias="codePaysEtrangerEtablissement",
        description="Code of the foreign country for an establishment located outside France.",
    )
    libelle_pays_etranger_etablissement: str | None = Field(
        None,
        alias="libellePaysEtrangerEtablissement",
        description="Label of the foreign country for an establishment located outside France.",
    )
    identifiant_adresse_etablissement: str | None = Field(
        None,
        alias="identifiantAdresseEtablissement",
        description="Unique identifier of the establishment's address.",
    )
    coordonnee_lambert_abscisse_etablissement: str | None = Field(
        None,
        alias="coordonneeLambertAbscisseEtablissement",
        description="Lambert coordinate X (abscissa) of the establishment's address.",
    )
    coordonnee_lambert_ordonnee_etablissement: str | None = Field(
        None,
        alias="coordonneeLambertOrdonneeEtablissement",
        description="Lambert coordinate Y (ordinate) of the establishment's address.",
    )

    model_config = {"populate_by_name": True}


class Etablissement(BaseModel):
    siren: str | None = Field(
        None,
        alias="siren",
        description="Siren number of the legal unit (entreprise) to which the establishment belongs. 9 digits.",
    )
    nic: str | None = Field(
        None,
        alias="nic",
        description="Internal classification number (NIC) of the establishment. 5 characters.",
    )
    siret: str | None = Field(
        None,
        alias="siret",
        description="Siret number of the establishment. Concatenation of siren (9 digits) and nic (5 digits).",
    )
    statut_diffusion_etablissement: str | None = Field(
        None,
        alias="statutDiffusionEtablissement",
        description="Diffusion status of the establishment. Always 'O' (publicly diffusable).",
    )
    # date_creation_etablissement: datetime | None = Field(
    #     None,
    #     alias="dateCreationEtablissement",
    #     description="Date of creation of the establishment. Format: YYYY-MM-DD.",
    # )
    date_creation_etablissement: str | None = Field(
        None,
        alias="dateCreationEtablissement",
        description="Date of creation of the establishment. Format: YYYY-MM-DD.",
    )
    etat_etablissement: str | None = Field(
        None,
        alias="etatEtablissement",
        description="Administrative state of the establishment. A = active, F = closed (fermé).",
    )
    # date_effet_etat_etablissement: datetime | None = Field(
    #     None,
    #     alias="dateEffetEtatEtablissement",
    #     description="Effective date of the establishment's administrative state.",
    # )
    date_effet_etat_etablissement: str | None = Field(
        None,
        alias="dateEffetEtatEtablissement",
        description="Effective date of the establishment's administrative state.",
    )
    etablissement_siege: bool | None = Field(
        None,
        alias="etablissementSiege",
        description="Indicator specifying whether the Siret is that of the head office (siège).",
    )
    enseigne1_etablissement: str | None = Field(
        None,
        alias="enseigne1Etablissement",
        description="First line of the establishment's trade name (enseigne).",
    )
    enseigne2_etablissement: str | None = Field(
        None,
        alias="enseigne2Etablissement",
        description="Second line of the establishment's trade name (enseigne).",
    )
    enseigne3_etablissement: str | None = Field(
        None,
        alias="enseigne3Etablissement",
        description="Third line of the establishment's trade name (enseigne).",
    )
    nom_commercial_etablissement: str | None = Field(
        None,
        alias="nomCommercialEtablissement",
        description="Commercial name under which the establishment is known to the public.",
    )
    activite_principale_etablissement: str | None = Field(
        None,
        alias="activitePrincipaleEtablissement",
        description="Principal activity (APE code) of the establishment. 4 digits + 1 letter from the French NAF nomenclature.",
    )
    nomenclature_activite_principale_etablissement: str | None = Field(
        None,
        alias="nomenclatureActivitePrincipaleEtablissement",
        description="Nomenclature used to code the establishment's principal activity (e.g., NAF25, NAFRev2).",
    )
    # date_effet_activite_principale_etablissement: datetime | None = Field(
    #     None,
    #     alias="dateEffetActivitePrincipaleEtablissement",
    #     description="Effective date of the establishment's principal activity coding.",
    # )
    date_effet_activite_principale_etablissement: str | None = Field(
        None,
        alias="dateEffetActivitePrincipaleEtablissement",
        description="Effective date of the establishment's principal activity coding.",
    )
    activite_principale_naf08_etablissement: str | None = Field(
        None,
        alias="activitePrincipaleNAF08Etablissement",
        description="Principal activity of the establishment coded specifically according to the NAF 2008 (NAF rév. 2) nomenclature.",
    )
    # date_effet_naf08_etablissement: datetime | None = Field(
    #     None,
    #     alias="dateEffetNAF08Etablissement",
    #     description="Effective date of the NAF 2008 activity coding for the establishment.",
    # )
    date_effet_naf08_etablissement: str | None = Field(
        None,
        alias="dateEffetNAF08Etablissement",
        description="Effective date of the NAF 2008 activity coding for the establishment.",
    )
    activite_principale_registre_metiers_etablissement: str | None = Field(
        None,
        alias="activitePrincipaleRegistreMetiersEtablissement",
        description="Principal activity of the establishment as registered in the Répertoire des Métiers (Trades Directory).",
    )
    caractere_employeur_etablissement: str | None = Field(
        None,
        alias="caractereEmployeurEtablissement",
        description="Employer status of the establishment. O = yes, N = no, null = not applicable.",
    )
    # date_dernier_traitement_etablissement: datetime | None = Field(
    #     None,
    #     alias="dateDernierTraitementEtablissement",
    #     description="Date of the last update made to the Sirene directory for this establishment. Format: YYYY-MM-DDTHH:MM:SS.",
    # )
    date_dernier_traitement_etablissement: str | None = Field(
        None,
        alias="dateDernierTraitementEtablissement",
        description="Date of the last update made to the Sirene directory for this establishment. Format: YYYY-MM-DDTHH:MM:SS.",
    )
    adresse_etablissement: AdresseEtablissement | None = Field(
        None,
        alias="adresseEtablissement",
        description="Nested address structure containing all address-related fields for the establishment.",
    )
    score: float | None = Field(
        None,
        alias="score",
        description="Relevance score of the establishment in multi-criteria search results.",
    )
