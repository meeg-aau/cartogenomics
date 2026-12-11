"""SampleSift collection behind the public sample map.

Every field listed here, plus exact coordinates, is publicly downloadable.
"""

from samplesift.django import Point, SampleSiftCollection, registry

from samples.models import Sample


@registry.register
class SampleCollection(SampleSiftCollection):
    fields = [
        "biosample",
        "source_dataset",
        "inferred_country_code",
        "region",
        "ontology",
        "geography_check_status",
    ]
    geometry = Point(longitude="longitude", latitude="latitude")

    class Meta:
        model = Sample
        api_name = "samples"
        record_label = "biosample"
        record_url = "https://www.ebi.ac.uk/biosamples/samples/{biosample}"

    class Query:
        default_ordering = ["biosample"]
