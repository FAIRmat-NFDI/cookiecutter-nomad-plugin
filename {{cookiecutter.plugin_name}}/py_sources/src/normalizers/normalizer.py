from typing import (
    TYPE_CHECKING,
)

if TYPE_CHECKING:
    from nomad.datamodel.datamodel import (
        EntryArchive,
    )
    from structlog.stdlib import (
        BoundLogger,
    )

from nomad.config import config
from nomad.normalizing import Normalizer

configuration = config.get_plugin_entry_point(
    '{{cookiecutter.module_name}}.normalizers:normalizer_entry_point'
)


class NewNormalizer(Normalizer):
    domain = None

    def normalize(self, archive: 'EntryArchive', logger: 'BoundLogger') -> None:
        super().normalize(archive, logger)
        logger.info('NewNormalizer.normalize', parameter=configuration.parameter)
        # TODO: Add your normalization logic here. Keep in mind that this runs for
        # every entry, so only modify archives your normalizer is responsible for and
        # avoid overwriting values that were set by parsers or other normalizers.
