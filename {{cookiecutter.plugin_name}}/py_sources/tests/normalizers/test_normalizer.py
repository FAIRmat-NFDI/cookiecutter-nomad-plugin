from nomad.datamodel import EntryArchive, EntryMetadata
from nomad.normalizing import Normalizer
from nomad.utils import get_logger

from {{cookiecutter.module_name}}.normalizers import normalizer_entry_point
from {{cookiecutter.module_name}}.normalizers.normalizer import NewNormalizer


def test_entry_point_loads_normalizer():
    assert isinstance(normalizer_entry_point.load(), Normalizer)


def test_normalizer():
    archive = EntryArchive(metadata=EntryMetadata())
    NewNormalizer().normalize(archive, get_logger(__name__))

    # TODO: Add assertions for what your normalizer adds to or changes in the archive.
