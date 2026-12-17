from pyoxigraph import NamedNode

from pyrdf_prefix import PredefinedNamespace


class V(PredefinedNamespace):
    """DataVocabulary (defunct)"""

    # Conversion-Date: 2026-12-17T14:12+00:00
    # Source: https://web.archive.org/web/20090602074125/http://rdf.data-vocabulary.org/rdf.xml

    _nsBaseIri = "http://rdf.data-vocabulary.org/#"
    _issueWarning = True
    _withContainerMembershipProperty = False
    _nonPyIdentifiers = ("Review-aggregate",)

    Organization: NamedNode
    """Organization Class"""
    Person: NamedNode
    """Person Class"""
    PostalAddress: NamedNode
    """Address Class"""
    Product: NamedNode
    """Product Class"""
    Review: NamedNode
    """Review Class"""
