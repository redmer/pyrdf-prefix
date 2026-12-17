from pyoxigraph import NamedNode

from pyrdf_prefix import PredefinedNamespace


class WGS(PredefinedNamespace):
    """Basic Geo (WGS84 lat/long) Vocabulary"""

    # Conversion-Date: 2026-12-17T13:24+00:00
    # Source: https://www.w3.org/2003/01/geo/wgs84_pos

    _nsBaseIri = "http://www.w3.org/2003/01/geo/wgs84_pos#"
    _issueWarning = True
    _withContainerMembershipProperty = False
    _nonPyIdentifiers = ()

    Point: NamedNode
    """A point, typically described using a coordinate system relative to Earth, such as WGS84.
  """
    SpatialThing: NamedNode
    """Anything with spatial extent, i.e. size, shape, or position.
 e.g. people, places, bowling balls, as well as abstract areas like cubes.
"""
    alt: NamedNode
    """The WGS84 altitude of a SpatialThing (decimal meters 
above the local reference ellipsoid)."""
    lat: NamedNode
    """The WGS84 latitude of a SpatialThing (decimal degrees)."""
    lat_long: NamedNode
    """A comma-separated representation of a latitude, longitude coordinate."""
    location: NamedNode
    """The relation between something and the point, 
 or other geometrical thing in space, where it is.  For example, the realtionship between
 a radio tower and a Point with a given lat and long.
 Or a relationship between a park and its outline as a closed arc of points, or a road and
 its location as a arc (a sequence of points).
 Clearly in practice there will be limit to the accuracy of any such statement, but one would expect
 an accuracy appropriate for the size of the object and uses such as mapping .
 """
    long: NamedNode
    """The WGS84 longitude of a SpatialThing (decimal degrees)."""
