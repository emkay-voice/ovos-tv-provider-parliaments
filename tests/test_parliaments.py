from ovos_media_provider_tv.provider import fits
from ovos_tv_provider_parliaments import ParliamentsProvider, read

LANGS = ["ca-ES", "da-DK", "de-DE", "en-US", "es-ES", "eu-ES", "fr-FR", "gl-ES", "it-IT", "nb-NO", "nl-NL", "pt-BR", "pt-PT", "sv-SE"]


def test_the_channels():
    channels = ParliamentsProvider().channels("da-DK", "DK")
    assert len(channels) == 17 and not any(fits(c) for c in channels)
    assert channels[0].name == "Folketinget" and channels[0].listing == ("DK", "Folketinget")
    assert "irlands parlament" in channels[1].says and channels[1].listing == ("IE", "Oireachtas TV")
    assert ParliamentsProvider().channels("xx-XX", "DK")[0].says[-1] == "danish parliament"


def test_ones_own_country_is_first():
    assert [c.name for c in ParliamentsProvider().channels("nl-NL", "NL")][:2] == ["Tweede Kamer", "Tweede Kamer Actualiteiten"]


def test_no_two_channels_have_the_same_name():
    for lang in LANGS:
        said = [s for c in ParliamentsProvider().channels(lang, "DK") for s in c.says]
        assert len(said) == len(set(said)), lang


def test_every_channel_has_its_conditions():
    assert all(c["terms"].startswith("https://") for c in read("channels.json"))
    assert set(read("says.json")["da-DK"]) <= {c["id"] for c in read("channels.json")}
    assert sorted(ParliamentsProvider.terms) == LANGS == sorted(read("says.json"))
