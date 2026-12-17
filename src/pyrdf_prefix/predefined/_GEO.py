from pyoxigraph import NamedNode

from pyrdf_prefix import PredefinedNamespace


class GEO(PredefinedNamespace):
    """GeoSPARQL Ontology"""

    # Conversion-Date: 2026-12-17T14:12+00:00
    # Source: https://raw.githubusercontent.com/opengeospatial/ogc-geosparql/refs/heads/master/geosparql-next/rdf/ontologies/geo.ttl

    _nsBaseIri = "http://www.opengis.net/ont/geosparql#"
    _issueWarning = True
    _withContainerMembershipProperty = False
    _nonPyIdentifiers = ()

    Feature: NamedNode
    """A Feature represents a uniquely identifiable phenomenon, for example a river or an apple. While such phenomena (and therefore the Features used to represent them) are bounded, their boundaries may be crisp (e.g., the declared boundaries of a state), vague (e.g., the delineation of a valley versus its neighboring mountains), and change with time (e.g., a storm front). While discrete in nature, Features may be created from continuous observations, such as an isochrone that determines the region that can be reached by ambulance within 5 minutes."""
    FeatureCollection: NamedNode
    """A collection of individual Features."""
    Geometry: NamedNode
    """Geometry can be used as a representation of the shape, extent or location of a Feature and may exist as a self-contained entity."""
    GeometryCollection: NamedNode
    """A collection of individual Geometries."""
    SpatialObject: NamedNode
    """Subclasses of this class are expected to be used for instance data."""
    SpatialObjectCollection: NamedNode
    """This is the superclass of Feature Collection and Geometry Collection."""
    asDGGS: NamedNode
    """The Discrete Global Grid System (DGGS) serialization of a Geometry"""
    asGML: NamedNode
    """The GML serialization of a Geometry"""
    asGeoJSON: NamedNode
    """The GeoJSON serialization of a Geometry"""
    asKML: NamedNode
    """The KML serialization of a Geometry"""
    asWKT: NamedNode
    """The WKT serialization of a Geometry"""
    coordinateDimension: NamedNode
    """The number of measurements or axes needed to describe the position of this Geometry in a coordinate system."""
    defaultGeometry: NamedNode
    """Duplicate properties defaultGeometry and hasDefaultGeometry exist because of an inconsistency between ontology and documentation in GeoSPARQL 1.0. Only hasDefaultGeometry is described in the documention."""
    dggsLiteral: NamedNode
    """A textual serialization of a Discrete Global Grid (DGGS) Geometry object."""
    dimension: NamedNode
    """The topological dimension of this geometric object, which must be less than or equal to the coordinate dimension. In non-homogeneous collections, this will return the largest topological dimension of the contained objects."""
    ehContains: NamedNode
    """States that the subject SpatialObject spatially contains the object SpatialObject. DE-9IM: T*TFF*FF*"""
    ehCoveredBy: NamedNode
    """States that the subject SpatialObject is spatially covered by the object SpatialObject. DE-9IM: TFF*TFT**"""
    ehCovers: NamedNode
    """States that the subject SpatialObject spatially covers the object SpatialObject. DE-9IM: T*TFT*FF*"""
    ehDisjoint: NamedNode
    """States that the subject SpatialObject is spatially disjoint from the object SpatialObject. DE-9IM: FF*FF****"""
    ehEquals: NamedNode
    """States that the subject SpatialObject spatially equals the object SpatialObject. DE-9IM: TFFFTFFFT"""
    ehInside: NamedNode
    """States that the subject SpatialObject is spatially inside the object SpatialObject. DE-9IM: TFF*FFT**"""
    ehMeet: NamedNode
    """States that the subject SpatialObject spatially meets the object SpatialObject. DE-9IM: FT******* ^ F**T***** ^ F***T****"""
    ehOverlap: NamedNode
    """States that the subject SpatialObject spatially overlaps the object SpatialObject. DE-9IM: T*T***T**"""
    geoJSONLiteral: NamedNode
    """A GeoJSON serialization of a Geometry object."""
    gmlLiteral: NamedNode
    """A GML serialization of a Geometry object."""
    hasArea: NamedNode
    """The area of a Spatial Object."""
    hasBoundingBox: NamedNode
    """The minimum or smallest bounding or enclosing box of a given Feature."""
    hasCentroid: NamedNode
    """The arithmetic mean position of all the Geometry points of a given Feature."""
    hasDefaultGeometry: NamedNode
    """Duplicate properties defaultGeometry and hasDefaultGeometry exist because of an inconsistency between ontology and documentation in GeoSPARQL 1.0. Only hasDefaultGeometry is described in the documention."""
    hasGeometry: NamedNode
    """A spatial representation for a given Feature."""
    hasLength: NamedNode
    """The length of a Spatial Object."""
    hasMetricArea: NamedNode
    """The area of a Spatial Object in square meters."""
    hasMetricLength: NamedNode
    """The length of a Spatial Object in meters."""
    hasMetricPerimeterLength: NamedNode
    """The length of the perimeter of a Spatial Object in meters."""
    hasMetricSize: NamedNode
    """Subproperties of this property are used to indicate the size of a Spatial Object, as a measurement or estimate of one or more dimensions of the Spatial Object's spatial presence. Units are always metric (meter, square meter or cubic meter)."""
    hasMetricSpatialAccuracy: NamedNode
    """Spatial accuracy is applicable when a Geometry is used to represent a Feature. It is expressed as a distance that indicates the truthfullness of the positions (coordinates) that define the Geometry. In this case accuracy defines a zone surrounding each coordinate within wich the real positions are known to be. The accuracy value defines this zone as a distance from the coordinate(s) in all directions (e.g. a line, a circle or a sphere, depending on spatial dimension)."""
    hasMetricSpatialResolution: NamedNode
    """Spatial resolution specifies the level of detail of a Geometry. It the smallest dinstinguishable distance between spatially adjacent coordinates."""
    hasMetricVolume: NamedNode
    """The volume of a Spatial Object in cubic meters."""
    hasPerimeterLength: NamedNode
    """The length of the perimeter of a Spatial Object."""
    hasSerialization: NamedNode
    """Connects a Geometry object with its text-based serialization."""
    hasSize: NamedNode
    """The recommended way to specify size is by using a subproperty of hasMetricSize. Subproperties of hasSize can be used if more complex expressions are necessary, for example if the unit of length can not be converted to meter, or if additional data are needed to describe the measurement or estimate."""
    hasSpatialAccuracy: NamedNode
    """Spatial accuracy is applicable when a Geometry is used to represent a Feature. It is expressed as a distance that indicates the truthfullness of the positions (coordinates) that define the Geometry. In this case accuracy defines a zone surrounding each coordinate within wich the real positions are known to be. The accuracy value defines this zone as a distance from the coordinate(s) in all directions (e.g. a line, a circle or a sphere, depending on spatial dimension)."""
    hasSpatialResolution: NamedNode
    """Spatial resolution specifies the level of detail of a Geometry. It the smallest distinguishable distance between spatially adjacent coordinates."""
    hasVolume: NamedNode
    """The volume of a three-dimensional Spatial Object."""
    isEmpty: NamedNode
    """(true) if this geometric object is the empty Geometry. If true, then this geometric object represents the empty point set for the coordinate space."""
    isSimple: NamedNode
    """(true) if this geometric object has no anomalous geometric points, such as self intersection or self tangency."""
    kmlLiteral: NamedNode
    """A KML serialization of a Geometry object."""
    rcc8dc: NamedNode
    """States that the subject SpatialObject is spatially disjoint from the object SpatialObject. DE-9IM: FFTFFTTTT"""
    rcc8ec: NamedNode
    """States that the subject SpatialObject spatially meets the object SpatialObject. DE-9IM: FFTFTTTTT"""
    rcc8eq: NamedNode
    """States that the subject SpatialObject spatially equals the object SpatialObject. DE-9IM: TFFFTFFFT"""
    rcc8ntpp: NamedNode
    """States that the subject SpatialObject is spatially inside the object SpatialObject. DE-9IM: TFFTFFTTT"""
    rcc8ntppi: NamedNode
    """States that the subject SpatialObject spatially contains the object SpatialObject. DE-9IM: TTTFFTFFT"""
    rcc8po: NamedNode
    """States that the subject SpatialObject spatially overlaps the object SpatialObject. DE-9IM: TTTTTTTTT"""
    rcc8tpp: NamedNode
    """States that the subject SpatialObject is spatially covered by the object SpatialObject. DE-9IM: TFFTTFTTT"""
    rcc8tppi: NamedNode
    """States that the subject SpatialObject spatially covers the object SpatialObject. DE-9IM: TTTFTTFFT"""
    rcc9cr: NamedNode
    """States that the subject SpatialObject spatially crosses the object SpatialObject. DE-9IM: T*TFFTT** v TFT*F*TT* v TFTFFFTFT v TTTFFFTTT v TFTTFTTFT"""
    rcc9dc: NamedNode
    """States that the subject SpatialObject is spatially disjoint from the object SpatialObject. DE-9IM: FFTFFTTTT"""
    rcc9ec: NamedNode
    """States that the subject SpatialObject spatially meets the object SpatialObject. DE-9IM: FFTFTTTTT"""
    rcc9eq: NamedNode
    """States that the subject SpatialObject spatially equals the object SpatialObject. DE-9IM: TFFFTFFFT"""
    rcc9ntpp: NamedNode
    """States that the subject SpatialObject is spatially inside the object SpatialObject. DE-9IM: TFFTFFTTT"""
    rcc9ntppi: NamedNode
    """States that the subject SpatialObject spatially contains the object SpatialObject. DE-9IM: TTTFFTFFT"""
    rcc9po: NamedNode
    """States that the subject SpatialObject spatially overlaps the object SpatialObject. DE-9IM: TTTTTTTTT"""
    rcc9tpp: NamedNode
    """States that the subject SpatialObject is spatially covered by the object SpatialObject. DE-9IM: TFFTTFTTT"""
    rcc9tppi: NamedNode
    """States that the subject SpatialObject spatially covers the object SpatialObject. DE-9IM: TTTFTTFFT"""
    sfContains: NamedNode
    """States that the subject SpatialObject spatially contains the object SpatialObject. DE-9IM: T*****FF*"""
    sfCrosses: NamedNode
    """States that the subject SpatialObject spatially crosses the object SpatialObject. DE-9IM: T*T******"""
    sfDisjoint: NamedNode
    """States that the subject SpatialObject is spatially disjoint from the object SpatialObject. DE-9IM: FF*FF****"""
    sfEquals: NamedNode
    """States that the subject SpatialObject spatially equals the object SpatialObject. DE-9IM: TFFFTFFFT"""
    sfIntersects: NamedNode
    """States that the subject SpatialObject is not spatially disjoint from the object SpatialObject. DE-9IM: T******** ^ *T******* ^ ***T***** ^ ****T****"""
    sfOverlaps: NamedNode
    """States that the subject SpatialObject spatially overlaps the object SpatialObject. DE-9IM: T*T***T**"""
    sfTouches: NamedNode
    """States that the subject SpatialObject spatially touches the object SpatialObject. DE-9IM: FT******* ^ F**T***** ^ F***T****"""
    sfWithin: NamedNode
    """States that the subject SpatialObject is spatially within the object SpatialObject. DE-9IM: T*F**F***"""
    spatialDimension: NamedNode
    """The number of measurements or axes needed to describe the spatial position of this Geometry in a coordinate system."""
    wktLiteral: NamedNode
    """A Well-known Text serialization of a Geometry object."""
