from typing import Any

from pydantic import BaseModel, Field


class InpiUserInfoModel(BaseModel):
    id: int = Field(..., description="User ID")
    roles: list[str] = Field(..., description="User roles")
    email: str = Field(..., description="User email")
    firstname: str = Field(..., description="User first name")
    lastname: str = Field(..., description="User last name")
    civilityCode: str = Field(..., description="User civility code")
    address1: str = Field(..., description="User address")
    zipCode: str = Field(..., description="User zip code")
    city: str = Field(..., description="User city")
    countryCode: str = Field(..., description="User country code")
    isManager: bool = Field(False, description="User manager status")
    mobilePhone: str = Field(..., description="User mobile phone")
    lastLogin: str = Field(..., description="User last login")
    statusHabilitation: str = Field(..., description="User status habilitation")
    active: bool = Field(True, description="User active status")
    originCreation: str = Field(..., description="User origin creation")
    isSuperUser: bool = Field(False, description="Is super user")


class InpiLoginModel(BaseModel):
    token: str = Field(..., description="Authentication token")
    user: InpiUserInfoModel = Field(..., description="User information")


class FormalityHistoryModel(BaseModel):
    dateIntegration: str | None = Field(
        None, description="Formality history date integration"
    )
    codeEvenement: str | None = Field(
        None, description="Formality history code événement"
    )
    numeroLiasse: str | None = Field(
        None, description="Formality history numéro liasse"
    )
    dateEffet: str | None = Field(None, description="Formality history date effet")
    cheminDateEffet: str | None = Field(
        None, description="Formality history chemin date effet"
    )
    cheminDateEffetId: str | None = Field(
        None, description="Formality history chemin date effet ID"
    )


class OtherEstablishmentsActivitiesModel(BaseModel):
    categoryCode: int = Field(..., description="Category code of the activity")
    activiteId: str = Field(..., description="Activity ID")
    indicateurPrincipal: bool = Field(
        ..., description="Indicates if the activity is the main one"
    )
    indicateurProlongement: bool = Field(
        False, description="Indicates if the activity is an extension"
    )
    dateDebut: str = Field(..., description="Start date of the activity")
    exerciceActivite: str | None = Field(None, description="Exercise activity")
    indicateurNonSedentaire: bool = Field(
        False, description="Indicates if the activity is non-sedentary"
    )
    formeExercice: str = Field(..., description="Form of exercise")
    categorisationActivite1: str = Field(
        ..., description="First categorization of the activity"
    )
    categorisationActivite2: str = Field(
        ..., description="Second categorization of the activity"
    )
    categorisationActivite3: str = Field(
        ..., description="Third categorization of the activity"
    )
    codeAprm: str | None = Field(None, description="APRM code of the activity")
    descriptionDetaillee: str = Field(
        ..., description="Detailed description of the activity"
    )
    indicateurActiviteeApe: bool = Field(
        False, description="Indicates if the activity is related to APE"
    )
    precisionActivite: dict | None = Field(
        default_factory=dict, description="Precision of the activity"
    )
    precisionAutre: str | None = Field(None, description="Precision of other activity")
    indicateurArtisteAuteur: bool = Field(
        False, description="Indicates if the person is an artist-author"
    )
    indicateurMarinProfessionnel: bool = Field(
        False, description="Indicates if the person is a professional sailor"
    )
    rolePrincipalPourEntreprise: bool = Field(
        ..., description="Indicates if the person has a principal role in the company"
    )
    codeApe: str = Field(..., description="APE code of the activity")
    activiteRattacheeEirl: bool = Field(
        False, description="Indicates if the activity is attached to an EIRL"
    )
    indicateurPremiereActivite: bool = Field(
        False, description="Indicates if this is the first activity"
    )
    origine: dict | None = Field(None, description="Origin information")
    jqpa: dict | None = Field(None, description="JQPA information")
    isLocationGeranceOrGeranceMandat: bool = Field(
        False,
        description="Indicates if the activity is under location gérance or gérance mandat",
    )
    metierArt: bool = Field(
        False, description="Indicates if the person practices an art profession"
    )


class OtherEstablishmentAddressModel(BaseModel):
    roleAdressePresent: bool = Field(
        ...,
        description="Indicates whether the address role is present.",
    )
    codePostalPresent: bool = Field(
        ...,
        description="Indicates whether the postal code is present.",
    )
    communePresent: bool = Field(
        ...,
        description="Indicates whether the municipality is present.",
    )
    codeInseeCommunePresent: bool = Field(
        ...,
        description="Indicates whether the INSEE code of the municipality is present.",
    )
    typeVoiePresent: bool = Field(
        ...,
        description="Indicates whether the street type is present.",
    )
    voiePresent: bool = Field(
        ...,
        description="Indicates whether the street name is present.",
    )
    voieCodifieePresent: bool = Field(
        ...,
        description="Indicates whether the codified street name is present.",
    )
    numVoiePresent: bool = Field(
        ...,
        description="Indicates whether the street number is present.",
    )
    indiceRepetitionPresent: bool = Field(
        ...,
        description="Indicates whether the repetition index is present.",
    )
    distributionSpecialePresent: bool = Field(
        ...,
        description="Indicates whether the special distribution is present.",
    )
    communeAnciennePresent: bool = Field(
        ...,
        description="Indicates whether the former municipality is present.",
    )
    rgpdPresent: bool = Field(
        ...,
        description="Indicates whether the GDPR information is present.",
    )


class ContentPersonOtherEstablishmentsModel(BaseModel):
    descriptionEtablissement: dict = Field(
        ..., description="Description of the establishment"
    )
    adresse: OtherEstablishmentAddressModel = Field(
        ..., description="Address of the establishment"
    )
    registreAnterieur: dict | None = Field(
        None, description="Description of the establishment"
    )
    activites: list[OtherEstablishmentsActivitiesModel] | None = Field(
        None, description="Activities of the establishment"
    )


class ContentPersonModel(BaseModel):
    adresseEntreprise: dict = Field(
        default_factory=dict, description="Enterprise address"
    )
    etablissementPrincipal: dict = Field(
        default_factory=dict, description="Main establishment"
    )
    autresEtablissements: list[ContentPersonOtherEstablishmentsModel] = Field(
        ..., description="Other establishments"
    )
    composition: dict = Field(default_factory=dict, description="Composition")
    identite: dict = Field(default_factory=dict, description="Identity")
    structureEntreprise: dict = Field(
        default_factory=dict, description="Enterprise structure"
    )


class EnterpriseContentModel(BaseModel):
    succursaleOuFiliale: str = Field(
        ..., description="Enterprise succursale ou filiale"
    )
    formeExerciceActivitePrincipale: str = Field(
        ..., description="Enterprise forme exercice activité principale"
    )
    natureCreation: dict = Field(
        default_factory=dict, description="Enterprise nature creation"
    )
    personneMorale: ContentPersonModel = Field(
        ..., description="Enterprise personne morale"
    )
    registreAnterieur: dict = Field(
        default_factory=dict, description="Enterprise registre anterieur"
    )
    inscriptionsOffices: list = Field(
        default_factory=list, description="Enterprise succursale ou filiale"
    )


class InpiSearchEnterpriseFormalityModel(BaseModel):
    siren: str = Field(..., description="Enterprise SIREN")
    indicateurStructureEtablissement: bool = Field(
        ..., description="Indicateur structure établissement"
    )
    content: EnterpriseContentModel = Field(..., description="Enterprise content")
    diffusionINSEE: str = Field(..., description="Diffusion INSEE")
    typePersonne: str = Field(..., description="Type personne")
    diffusionCommerciale: bool = Field(..., description="Diffusion commerciale")
    historique: list[FormalityHistoryModel] = Field(
        default_factory=list, description="Enterprise historique"
    )
    formeJuridique: str = Field(..., description="Forme juridique")


class InpiSearchEnterpriseModel(BaseModel):
    id: str = Field(..., description="Enterprise ID")
    formality: InpiSearchEnterpriseFormalityModel = Field(
        ..., description="Enterprise formality"
    )
    siren: str = Field(..., description="Enterprise SIREN")
    updatedAt: str = Field(..., description="Last update timestamp")
    nombreRepresentantsActifs: int = Field(
        ..., description="Number of active representatives"
    )
    nombreEtablissementsOuverts: int = Field(
        ..., description="Number of open establishments"
    )
