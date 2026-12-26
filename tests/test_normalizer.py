"""Tests for core.normalizer."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.normalizer import normalize_filename, load_rules


def test_featuring_variants():
    assert normalize_filename("Song Feat. Artist.mp3") == "Song ft. Artist.mp3"
    assert normalize_filename("Song featuring Artist.mp3") == "Song ft. Artist.mp3"
    assert normalize_filename("Song ft. Artist.mp3") == "Song ft. Artist.mp3"
    assert normalize_filename("Song ft Artist.mp3") == "Song ft. Artist.mp3"
    assert normalize_filename("Song_ft_Artist.mp3") == "Song ft. Artist.mp3"


def test_website_removal():
    assert normalize_filename("Song (DawnFoxes.com).mp3") == "Song.mp3"
    assert normalize_filename("Song [DawnFoxes.com].mp3") == "Song.mp3"
    assert normalize_filename("Song www.example.com.mp3") == "Song.mp3"
    assert normalize_filename("Song http://example.com.mp3") == "Song.mp3"
    # Bracket not eaten by URL regex:
    assert normalize_filename("Song (http://example.com).mp3") == "Song.mp3"


def test_underscores():
    assert normalize_filename("Song_Name.mp3") == "Song Name.mp3"


def test_extension_preserved():
    assert normalize_filename("Song.MP3") == "Song.MP3"
    assert normalize_filename("Song.Flac") == "Song.Flac"
    assert normalize_filename("song.wav") == "song.wav"


def test_bracket_spacing():
    assert normalize_filename("Song(Official).mp3") == "Song (Official).mp3"
    assert normalize_filename("Song ( Official ).mp3") == "Song (Official).mp3"
    assert normalize_filename("Song [Interlude].mp3") == "Song [Interlude].mp3"


def test_punctuation_spacing():
    assert normalize_filename("Artist1,Artist2.mp3") == "Artist1, Artist2.mp3"
    assert normalize_filename("Artist1 , Artist2.mp3") == "Artist1, Artist2.mp3"


def test_no_change():
    assert normalize_filename("Clean Song.mp3") == "Clean Song.mp3"


def test_empty_result_falls_back():
    # All-URL filename must not become a hidden ".mp3"
    assert normalize_filename("http://example.com.mp3") == "http://example.com.mp3"


def test_load_rules_keys():
    rules = load_rules()
    for key in ("audio_formats", "website_tlds",
                "featuring_variants", "featuring_replacement"):
        assert key in rules


def test_upload_tags_removed_after_underscores():
    assert normalize_filename(
        "Europe_-_Superstitious_(Official_Music_Video)(256k).mp3"
    ) == "Europe - Superstitious.mp3"
    assert normalize_filename(
        "From_Ashes_To_New_-_What_I_Get_(Official_Audio)(128k).mp3"
    ) == "From Ashes To New - What I Get.mp3"
    assert normalize_filename(
        "Hollywood_Undead_-_Upside_Down_(Feat._Kellin_Quinn)_[Lyrics].mp3"
    ) == "Hollywood Undead - Upside Down (ft. Kellin Quinn).mp3"
    assert normalize_filename(
        "Saosin_-_You_re_Not_Alone_%5BMusic_Video_Lyrics%5D(128k).mp3"
    ) == "Saosin - You re Not Alone.mp3"
    assert normalize_filename(
        "1._Dead_By_April_-_Trapped_(CD-Q_+_Lyrics!)(128kbps).mp3"
    ) == "1. Dead By April - Trapped.mp3"


def test_trailing_upload_tags_removed():
    assert normalize_filename(
        "AC_DC_-_Back_In_Black__Official_Video_(128k).mp3"
    ) == "AC DC - Back In Black.mp3"
    assert normalize_filename(
        "Death_Cab_For_Cutie_-_Someday_You_Will_Be_Loved_Lyrics(128k).mp3"
    ) == "Death Cab For Cutie - Someday You Will Be Loved.mp3"


def test_domains_only_strip_configured_tlds():
    assert normalize_filename("Mr.Brightside.mp3") == "Mr.Brightside.mp3"
    assert normalize_filename("Heavy Metal (ft.Rahzel).mp3") == (
        "Heavy Metal (ft. Rahzel).mp3"
    )


def test_hyphen_separator_spacing():
    assert normalize_filename(
        "At_The_Skylines-_The_Amazing_Atom_Ft._Kellin_Quinn(128k).mp3"
    ) == "At The Skylines - The Amazing Atom ft. Kellin Quinn.mp3"
    assert normalize_filename("alt-J_-_Deadcrush.mp3") == (
        "alt-J - Deadcrush.mp3"
    )


def test_version_tags_removed():
    assert normalize_filename(
        "Fear_of_the_Dark_(2015_Remaster)(128k).mp3"
    ) == "Fear of the Dark.mp3"
    assert normalize_filename(
        "Strawberry Switcher(Pt. III).mp3"
    ) == "Strawberry Switcher.mp3"
    assert normalize_filename(
        "The_Vamps_-_Missing_You_(Live_At_The_O2_London,_2019)(128k).mp3"
    ) == "The Vamps - Missing You.mp3"
    assert normalize_filename(
        "Somebody_To_You_(Acoustic_Version)_By_The_Vamps(128k).mp3"
    ) == "Somebody To You By The Vamps.mp3"
    assert normalize_filename(
        "The_Plot_In_You_-_Disposable_Fix_LIVE_3_17_18(128kbps).mp3"
    ) == "The Plot In You - Disposable Fix.mp3"
    assert normalize_filename("Song [Remix].mp3") == "Song.mp3"


def test_meaningful_parentheses_preserved():
    assert normalize_filename("Habits (Stay High) .mp3") == (
        "Habits (Stay High).mp3"
    )
    assert normalize_filename("Rx (Medicate) .mp3") == "Rx (Medicate).mp3"
    assert normalize_filename(
        "The_Vamps_-_Oh_Cecilia_(Breaking_My_Heart)_ft._Shawn_Mendes.mp3"
    ) == (
        "The Vamps - Oh Cecilia (Breaking My Heart) "
        "ft. Shawn Mendes.mp3"
    )


def test_strip_artist_option():
    assert normalize_filename(
        "Europe_-_Superstitious_(Official_Music_Video)(256k).mp3",
        strip_artist=True,
    ) == "Superstitious.mp3"
    assert normalize_filename(
        "Artist - Song (Live).mp3", strip_artist=True
    ) == "Song.mp3"
    assert normalize_filename(
        "Song.mp3", strip_artist=True
    ) == "Song.mp3"
