import pydantic


class LawyersModel(pydantic.BaseModel):
    civilite: str | None = pydantic.Field(default=None)
    actif_salarie: bool = pydantic.Field(default=False)
    barreau: str | None = pydantic.Field(default=None, description="Bar association")
    barreau_id: str | None = pydantic.Field(default=None, description="Bar ID")
    av_cnbf_code: str | None = pydantic.Field(default=None, description="CNBF code")
    av_lang: str | None = pydantic.Field(default=None, description="Language")
    nom: str | None = pydantic.Field(default=None, description="Lawyer's firstname")
    prenom: str | None = pydantic.Field(default=None, description="Lawyer's lastname")
    av_bar_entree: str | None = pydantic.Field(default=None)
    cb_adresse_1: str | None = pydantic.Field(
        default=None, description="Address of the law firm"
    )
    cb_adresse_2: str | None = pydantic.Field(
        default=None, description="Additional address of the law firm"
    )
    cb_cp: str | None = pydantic.Field(default=None, description="Postal code")
    cb_ville: str | None = pydantic.Field(
        default=None, description="City of the law firm"
    )
    cb_tel: str | None = pydantic.Field(default=None, description="Phone")
    cb_fax: str | None = pydantic.Field(default=None, description="Fax")
    cb_siret_siren: str | None = pydantic.Field(default=None, description="SIRET/SIREN")
    cb_siret_nic: str | None = pydantic.Field(default=None)
    cb_raison_sociale: str | None = pydantic.Field(
        default=None, description="Name of the law firm"
    )
    ac_date_entree: str | None = pydantic.Field(default=None)
    cb_form_juri: str | None = pydantic.Field(default=None)
    av_mel_ordre: str | None = pydantic.Field(default=None)
    sp_libelle_1: str | None = pydantic.Field(default=None)
    sp_libelle_2: str | None = pydantic.Field(default=None)
    sp_libelle_3: str | None = pydantic.Field(default=None)
    ac_date_serment: str | None = pydantic.Field(default=None)
    av_date_exer: int | None = pydantic.Field(default=None)
    av_inscription: float | None = pydantic.Field(default=None)
