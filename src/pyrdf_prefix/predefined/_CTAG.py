from pyoxigraph import NamedNode

from pyrdf_prefix import PredefinedNamespace


class CTAG(PredefinedNamespace):
    """CommonTag (defunct)"""

    # Conversion-Date: 2026-12-17T14:12+00:00
    # Source: https://web.archive.org/web/20120115074831if_/http://commontag.org:80/ns

    _nsBaseIri = "http://commontag.org/ns#"
    _issueWarning = True
    _withContainerMembershipProperty = False
    _nonPyIdentifiers = ()

    AuthorTag: NamedNode
    """A Tag asserted by the author of a content resource."""
    AutoTag: NamedNode
    """A Tag asserted by an automated tool on a content resource."""
    ReaderTag: NamedNode
    """A Tag asserted by the reader (consumer) of a content resource."""
    Tag: NamedNode
    """A Common Tag associating a URI and a keyword to annotate a resource."""
    TaggedContent: NamedNode
    """Content which has one or more Common Tag."""
    isAbout: NamedNode
    """A resource (URI) representing the concepts described by the content."""
    label: NamedNode
    """A local, human-readable name for a Tag."""
    means: NamedNode
    """A a resource (URI) representing the conceptual meaning of a Tag."""
    tagged: NamedNode
    """Links a resource to a Common Tag."""
    taggingDate: NamedNode
    """The date the Tag was assigned."""
